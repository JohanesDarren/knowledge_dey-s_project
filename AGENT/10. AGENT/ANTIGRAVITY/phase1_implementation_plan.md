# Phase 1: Core System & Database — Implementation Plan (PRD)

## Goal
Design and implement the database schemas and core backend logic needed to support Darren's **Feedback, Complain & Rating** module in the JagoAI School platform. This phase is *database-only* — no frontend UI changes. It lays the foundation that Phases 2–4 will build upon.

---

## Background & Current Condition

The JagoAI School app lives at `D:\1. ASET JAGOAI\2. VIBE CODED\jagoaischool`. Key facts from codebase research:

| Aspect | Detail |
|:---|:---|
| **Stack** | Vite + React 18 (TS) frontend, Express + Node backend |
| **Database** | PostgreSQL 15 (via Docker) |
| **ORM** | Raw SQL via a custom `PgCompatPool` wrapper (NOT Sequelize/Prisma) |
| **Schema Init** | All tables created in [`server/db/init.ts`](file:///D:/1.%20ASET%20JAGOAI/2.%20VIBE%20CODED/jagoaischool/server/db/init.ts) via `CREATE TABLE IF NOT EXISTS` |
| **Auth** | Cookie-based sessions, RBAC via [`server/middleware/authorize.ts`](file:///D:/1.%20ASET%20JAGOAI/2.%20VIBE%20CODED/jagoaischool/server/middleware/authorize.ts) |
| **ID Generation** | `genId()` from [`server/lib/ids.ts`](file:///D:/1.%20ASET%20JAGOAI/2.%20VIBE%20CODED/jagoaischool/server/lib/ids.ts) |
| **User Roles** | `admin`, `student`/`learner`, `mentor`, `instructor`, `tentor` |

### What Already Exists (DO NOT duplicate)

| Feature | Table | Route File | Notes |
|:---|:---|:---|:---|
| **Course Reviews** | `course_reviews` | `courses.routes.ts` | 5-star rating + reviewText, per-course, moderated by admin. Has `mentorReply` column. |
| **Support Tickets** | `support_tickets` | `support.routes.ts` | Basic CRUD: create (learner), list (admin), reply (admin), status workflow (OPEN→IN_PROGRESS→RESOLVED). |
| **Certificates** | `certificates` + `certificate_templates` | `certificates.routes.ts` | Admin-issued. Has revoke flow. **NO ECOL gate.** |

### What Does NOT Exist Yet (we build these)

| Feature | Status |
|:---|:---|
| **Complaint Categories/Channels** (WA, Email, Article) | ❌ No table or route |
| **Tentor/Mentor-specific Ratings** | ❌ `course_reviews` only rates courses, not individual tentors |
| **Learning Path Feedback** | ❌ No table — `course_reviews` is course-only |
| **ECOL (End-of-Course/Learning feedback)** | ❌ No table, no gate in certificate flow |
| **General Platform Feedback** | ❌ No table |

---

## User Review Required

> [!IMPORTANT]
> **Decision: Should `tentor_ratings` be separate from `course_reviews`?**
> Currently `course_reviews` rates a *course* (the content), and the mentor name is derived from the course's `mentorName` field. I propose creating a **separate `tentor_ratings`** table so we can rate a *person* (tentor) independently of the course — this aligns with the whiteboard's "Rating Tentor" and "Analisis Mentor Masuk di Tentor" tasks.

> [!IMPORTANT]
> **Decision: ECOL blocking behavior.**
> The plan gates certificate download on ECOL completion. Should the block happen:
> - **(A) At certificate generation** — admin cannot issue a certificate until ECOL is filled (harder to enforce since admin generates manually), OR
> - **(B) At certificate download/render** — certificate is issued normally, but the learner cannot view/download it until ECOL is submitted (recommended, non-disruptive).

> [!WARNING]
> **Existing `support_tickets` table.** The basic ticket system already works. Phase 2 will *extend* it (not replace it) with categories and channel tracking. This Phase 1 plan only adds the `category` and `channel` columns to prepare for that.

---

## Open Questions

> [!IMPORTANT]
> **Q1:** What are the ECOL survey fields? I'll assume a minimal structure: overall rating (1–5), text feedback, and a JSON blob for future custom questions. Please confirm or provide the actual ECOL form fields.

> [!IMPORTANT]
> **Q2:** For `tentor_ratings`, should a learner be able to rate a tentor **per session/course** or **once globally**? I'll assume per-course (a learner rates the tentor who teaches that specific course).

---

## Proposed Changes

### Component 1: Database Schema (server/db/init.ts)

All new tables will be added to the existing `initDb()` function in [`server/db/init.ts`](file:///D:/1.%20ASET%20JAGOAI/2.%20VIBE%20CODED/jagoaischool/server/db/init.ts), following the same `CREATE TABLE IF NOT EXISTS` pattern. The `SCHEMA_VERSION` constant will be bumped from `3` → `4`.

---

#### 1.1 [MODIFY] `support_tickets` table — Add category & channel columns

Extend the existing table to support categorization for Phase 2's multi-channel complaint system.

```sql
-- New columns on existing support_tickets table
ALTER TABLE support_tickets ADD COLUMN IF NOT EXISTS category VARCHAR(50) DEFAULT 'GENERAL';
ALTER TABLE support_tickets ADD COLUMN IF NOT EXISTS channel VARCHAR(30) DEFAULT 'TICKET';
ALTER TABLE support_tickets ADD COLUMN IF NOT EXISTS assignedTo VARCHAR(255);
ALTER TABLE support_tickets ADD COLUMN IF NOT EXISTS closedAt VARCHAR(50);
```

| Column | Type | Purpose |
|:---|:---|:---|
| `category` | VARCHAR(50) | `GENERAL`, `TECHNICAL`, `PAYMENT`, `COURSE`, `ACCOUNT` |
| `channel` | VARCHAR(30) | `TICKET`, `WHATSAPP`, `EMAIL`, `ARTICLE` |
| `assignedTo` | VARCHAR(255) | Admin user ID assigned to handle the ticket |
| `closedAt` | VARCHAR(50) | ISO timestamp when ticket was resolved/closed |

---

#### 1.2 [NEW] `tentor_ratings` table

A dedicated table for rating individual tentors/mentors, separate from course content reviews.

```sql
CREATE TABLE IF NOT EXISTS tentor_ratings (
  id VARCHAR(255) PRIMARY KEY,
  tentorId VARCHAR(255) NOT NULL,
  learnerId VARCHAR(255) NOT NULL,
  courseId VARCHAR(255),
  rating INTEGER NOT NULL CHECK (rating >= 1 AND rating <= 5),
  reviewText TEXT,
  teachingSkill INTEGER CHECK (teachingSkill >= 1 AND teachingSkill <= 5),
  communication INTEGER CHECK (communication >= 1 AND communication <= 5),
  helpfulness INTEGER CHECK (helpfulness >= 1 AND helpfulness <= 5),
  status VARCHAR(20) DEFAULT 'PUBLISHED',
  createdAt VARCHAR(50),
  updatedAt VARCHAR(50)
);
```

| Column | Purpose |
|:---|:---|
| `tentorId` | FK → `users.id` (the tentor being rated) |
| `learnerId` | FK → `users.id` (the student giving the rating) |
| `courseId` | Optional context — which course this rating is for |
| `rating` | Overall 1–5 score |
| `teachingSkill`, `communication`, `helpfulness` | Sub-dimension ratings for detailed analytics |
| `status` | `PUBLISHED`, `HIDDEN`, `FLAGGED` |

---

#### 1.3 [NEW] `learning_path_feedback` table

Feedback specifically for learning paths (not individual courses).

```sql
CREATE TABLE IF NOT EXISTS learning_path_feedback (
  id VARCHAR(255) PRIMARY KEY,
  learningPathId VARCHAR(255) NOT NULL,
  learnerId VARCHAR(255) NOT NULL,
  rating INTEGER NOT NULL CHECK (rating >= 1 AND rating <= 5),
  feedbackText TEXT,
  difficulty VARCHAR(20),
  wouldRecommend BOOLEAN DEFAULT true,
  status VARCHAR(20) DEFAULT 'PUBLISHED',
  createdAt VARCHAR(50)
);
```

| Column | Purpose |
|:---|:---|
| `learningPathId` | FK → `learning_paths.id` |
| `difficulty` | Learner's perceived difficulty: `TOO_EASY`, `JUST_RIGHT`, `TOO_HARD` |
| `wouldRecommend` | Boolean NPS-style flag |

---

#### 1.4 [NEW] `ecol_submissions` table (End-of-Course/Learning survey)

The critical ECOL table that gates certificate access.

```sql
CREATE TABLE IF NOT EXISTS ecol_submissions (
  id VARCHAR(255) PRIMARY KEY,
  learnerId VARCHAR(255) NOT NULL,
  courseId VARCHAR(255),
  learningPathId VARCHAR(255),
  overallRating INTEGER NOT NULL CHECK (overallRating >= 1 AND overallRating <= 5),
  feedbackText TEXT,
  contentQuality INTEGER CHECK (contentQuality >= 1 AND contentQuality <= 5),
  instructorRating INTEGER CHECK (instructorRating >= 1 AND instructorRating <= 5),
  platformExperience INTEGER CHECK (platformExperience >= 1 AND platformExperience <= 5),
  suggestions TEXT,
  surveyData TEXT,
  submittedAt VARCHAR(50) NOT NULL,
  UNIQUE (learnerId, courseId)
);
```

| Column | Purpose |
|:---|:---|
| `courseId` / `learningPathId` | What was completed (one must be non-null) |
| `overallRating` | Mandatory 1–5 score |
| `contentQuality`, `instructorRating`, `platformExperience` | Sub-dimension ratings |
| `suggestions` | Free-text improvement suggestions |
| `surveyData` | JSON blob for future custom survey questions |
| `UNIQUE(learnerId, courseId)` | One ECOL per learner per course |

---

#### 1.5 [NEW] `platform_feedback` table

General platform-wide feedback (not tied to a specific course or tentor).

```sql
CREATE TABLE IF NOT EXISTS platform_feedback (
  id VARCHAR(255) PRIMARY KEY,
  userId VARCHAR(255) NOT NULL,
  category VARCHAR(50) DEFAULT 'GENERAL',
  rating INTEGER CHECK (rating >= 1 AND rating <= 5),
  feedbackText TEXT NOT NULL,
  status VARCHAR(20) DEFAULT 'NEW',
  adminReply TEXT,
  adminReplyAt VARCHAR(50),
  createdAt VARCHAR(50)
);
```

---

### Component 2: ECOL Gate Logic (server/routes/certificates.routes.ts)

#### [MODIFY] `GET /api/certificates/:id/render`

Add an ECOL completion check before allowing certificate download.

```diff
 router.get('/api/certificates/:id/render', async (req, res) => {
   try {
     const [rows]: any = await pool.query('SELECT * FROM certificates WHERE id = ?', [req.params.id]);
     if (rows.length === 0) return res.status(404).json({ error: 'Sertifikat tidak ditemukan.' });
     const cert = rows[0];
     if (cert.status === 'REVOKED') {
       return res.status(410).json({ error: 'Sertifikat ini telah dicabut dan tidak dapat lagi diunduh.' });
     }
+    // ECOL gate: learner must submit end-of-course feedback before downloading
+    const user = (req as any).user;
+    if (user && user.id === cert.userId) {
+      const [ecolRows]: any = await pool.query(
+        'SELECT id FROM ecol_submissions WHERE learnerId = ? AND courseId = ?',
+        [user.id, cert.courseId]
+      );
+      if (ecolRows.length === 0) {
+        return res.status(403).json({
+          error: 'Anda harus mengisi ECOL (Evaluasi Akhir Kursus) sebelum mengunduh sertifikat.',
+          code: 'ECOL_REQUIRED',
+          courseId: cert.courseId
+        });
+      }
+    }
     const [courseRows]: any = await pool.query('SELECT mentorName FROM courses WHERE id = ?', [cert.courseId]);
```

> [!NOTE]
> The `code: 'ECOL_REQUIRED'` response lets the frontend detect this specific error and redirect the user to the ECOL form (to be built in Phase 3).

---

### Component 3: New API Routes (server/routes/feedback.routes.ts)

#### [NEW] `server/routes/feedback.routes.ts`

A new route file for all feedback, rating, and ECOL endpoints.

```typescript
import { Router } from 'express';
import { pool, genId, formatBackendError } from '../context';

const router = Router();

// ─── ECOL Submissions ────────────────────────────────────────────────────────

// POST /api/ecol — learner submits end-of-course/learning feedback
router.post('/api/ecol', async (req, res) => {
  try {
    const user = (req as any).user;
    if (!user) return res.status(401).json({ error: 'Login diperlukan.' });
    const { courseId, learningPathId, overallRating, feedbackText,
            contentQuality, instructorRating, platformExperience,
            suggestions, surveyData } = req.body;
    if (!courseId && !learningPathId)
      return res.status(400).json({ error: 'courseId atau learningPathId wajib diisi.' });
    if (!overallRating || overallRating < 1 || overallRating > 5)
      return res.status(400).json({ error: 'Rating keseluruhan (1-5) wajib diisi.' });

    // Check for duplicate
    if (courseId) {
      const [existing]: any = await pool.query(
        'SELECT id FROM ecol_submissions WHERE learnerId = ? AND courseId = ?',
        [user.id, courseId]
      );
      if (existing.length > 0)
        return res.status(409).json({ error: 'Anda sudah mengisi ECOL untuk kursus ini.' });
    }

    const id = genId();
    await pool.query(
      `INSERT INTO ecol_submissions (id, learnerId, courseId, learningPathId,
        overallRating, feedbackText, contentQuality, instructorRating,
        platformExperience, suggestions, surveyData, submittedAt)
       VALUES (?,?,?,?,?,?,?,?,?,?,?,?)`,
      [id, user.id, courseId || null, learningPathId || null,
       overallRating, feedbackText || null, contentQuality || null,
       instructorRating || null, platformExperience || null,
       suggestions || null, surveyData ? JSON.stringify(surveyData) : null,
       new Date().toISOString()]
    );
    res.status(201).json({ success: true, id });
  } catch (error: any) {
    res.status(500).json({ error: formatBackendError(error) });
  }
});

// GET /api/ecol/check/:courseId — check if learner has submitted ECOL
router.get('/api/ecol/check/:courseId', async (req, res) => {
  try {
    const user = (req as any).user;
    if (!user) return res.status(401).json({ error: 'Login diperlukan.' });
    const [rows]: any = await pool.query(
      'SELECT id FROM ecol_submissions WHERE learnerId = ? AND courseId = ?',
      [user.id, req.params.courseId]
    );
    res.json({ submitted: rows.length > 0 });
  } catch (error: any) {
    res.status(500).json({ error: formatBackendError(error) });
  }
});

// GET /api/ecol — admin: list all ECOL submissions
router.get('/api/ecol', async (req, res) => {
  try {
    const [rows] = await pool.query(
      'SELECT e.*, u.name as learnerName, c.title as courseTitle FROM ecol_submissions e LEFT JOIN users u ON e.learnerId = u.id LEFT JOIN courses c ON e.courseId = c.id ORDER BY e.submittedAt DESC'
    );
    res.json(rows);
  } catch (error: any) {
    res.status(500).json({ error: formatBackendError(error) });
  }
});

// ─── Tentor Ratings ──────────────────────────────────────────────────────────

// POST /api/tentor-ratings — learner rates a tentor
router.post('/api/tentor-ratings', async (req, res) => {
  try {
    const user = (req as any).user;
    if (!user) return res.status(401).json({ error: 'Login diperlukan.' });
    const { tentorId, courseId, rating, reviewText,
            teachingSkill, communication, helpfulness } = req.body;
    if (!tentorId || !rating)
      return res.status(400).json({ error: 'tentorId dan rating wajib diisi.' });

    const id = genId();
    await pool.query(
      `INSERT INTO tentor_ratings (id, tentorId, learnerId, courseId, rating,
        reviewText, teachingSkill, communication, helpfulness, status, createdAt)
       VALUES (?,?,?,?,?,?,?,?,?,?,?)`,
      [id, tentorId, user.id, courseId || null, rating,
       reviewText || null, teachingSkill || null, communication || null,
       helpfulness || null, 'PUBLISHED', new Date().toISOString()]
    );
    res.status(201).json({ success: true, id });
  } catch (error: any) {
    res.status(500).json({ error: formatBackendError(error) });
  }
});

// GET /api/tentor-ratings/:tentorId — get all ratings for a tentor
router.get('/api/tentor-ratings/:tentorId', async (req, res) => {
  try {
    const [rows] = await pool.query(
      `SELECT tr.*, u.name as learnerName, c.title as courseTitle
       FROM tentor_ratings tr
       LEFT JOIN users u ON tr.learnerId = u.id
       LEFT JOIN courses c ON tr.courseId = c.id
       WHERE tr.tentorId = ? AND tr.status = 'PUBLISHED'
       ORDER BY tr.createdAt DESC`,
      [req.params.tentorId]
    );
    res.json(rows);
  } catch (error: any) {
    res.status(500).json({ error: formatBackendError(error) });
  }
});

// GET /api/tentor-ratings — admin: analytics for all tentors
router.get('/api/tentor-ratings', async (req, res) => {
  try {
    const [rows] = await pool.query(
      `SELECT tr.tentorId, u.name as tentorName, u.avatar as tentorAvatar,
        COUNT(*) as totalRatings,
        ROUND(AVG(tr.rating), 2) as avgRating,
        ROUND(AVG(tr.teachingSkill), 2) as avgTeachingSkill,
        ROUND(AVG(tr.communication), 2) as avgCommunication,
        ROUND(AVG(tr.helpfulness), 2) as avgHelpfulness
       FROM tentor_ratings tr
       LEFT JOIN users u ON tr.tentorId = u.id
       GROUP BY tr.tentorId, u.name, u.avatar
       ORDER BY avgRating DESC`
    );
    res.json(rows);
  } catch (error: any) {
    res.status(500).json({ error: formatBackendError(error) });
  }
});

// ─── Learning Path Feedback ──────────────────────────────────────────────────

// POST /api/learning-path-feedback
router.post('/api/learning-path-feedback', async (req, res) => {
  try {
    const user = (req as any).user;
    if (!user) return res.status(401).json({ error: 'Login diperlukan.' });
    const { learningPathId, rating, feedbackText, difficulty, wouldRecommend } = req.body;
    if (!learningPathId || !rating)
      return res.status(400).json({ error: 'learningPathId dan rating wajib diisi.' });

    const id = genId();
    await pool.query(
      `INSERT INTO learning_path_feedback (id, learningPathId, learnerId, rating,
        feedbackText, difficulty, wouldRecommend, status, createdAt)
       VALUES (?,?,?,?,?,?,?,?,?)`,
      [id, learningPathId, user.id, rating,
       feedbackText || null, difficulty || null,
       wouldRecommend !== undefined ? wouldRecommend : true,
       'PUBLISHED', new Date().toISOString()]
    );
    res.status(201).json({ success: true, id });
  } catch (error: any) {
    res.status(500).json({ error: formatBackendError(error) });
  }
});

// ─── Platform Feedback ───────────────────────────────────────────────────────

// POST /api/feedback — any user submits general feedback
router.post('/api/feedback', async (req, res) => {
  try {
    const user = (req as any).user;
    if (!user) return res.status(401).json({ error: 'Login diperlukan.' });
    const { category, rating, feedbackText } = req.body;
    if (!feedbackText)
      return res.status(400).json({ error: 'Teks feedback wajib diisi.' });

    const id = genId();
    await pool.query(
      `INSERT INTO platform_feedback (id, userId, category, rating, feedbackText, status, createdAt)
       VALUES (?,?,?,?,?,?,?)`,
      [id, user.id, category || 'GENERAL', rating || null,
       feedbackText, 'NEW', new Date().toISOString()]
    );
    res.status(201).json({ success: true, id });
  } catch (error: any) {
    res.status(500).json({ error: formatBackendError(error) });
  }
});

// GET /api/feedback — admin: list all platform feedback
router.get('/api/feedback', async (req, res) => {
  try {
    const [rows] = await pool.query(
      `SELECT pf.*, u.name as userName, u.avatar as userAvatar
       FROM platform_feedback pf LEFT JOIN users u ON pf.userId = u.id
       ORDER BY pf.createdAt DESC`
    );
    res.json(rows);
  } catch (error: any) {
    res.status(500).json({ error: formatBackendError(error) });
  }
});

export default router;
```

---

### Component 4: Route Registration & Authorization

#### [MODIFY] `server/index.ts` — Register the new route file

```diff
 import supportRoutes from './routes/support.routes';
+import feedbackRoutes from './routes/feedback.routes';

 // ... after supportRoutes mount:
 app.use(supportRoutes);
+app.use(feedbackRoutes);
```

---

#### [MODIFY] `server/middleware/authorize.ts` — Add RBAC policies

```diff
   // Fase 5: Audit log + support management — admin only
   { methods: ['GET'], test: /^\/api\/audit-logs$/, roles: ['admin'] },
   { methods: ['GET', 'PUT'], test: /^\/api\/support\/all(\/|$)/, roles: ['admin'] },
   { methods: ['PUT'], test: /^\/api\/support\/[^/]+$/, roles: ['admin'] },
+
+  // Feedback & Rating module — Darren's jobdesk
+  // ECOL: any authenticated learner can submit; admin reads all
+  { methods: ['POST'], test: /^\/api\/ecol\/?$/, roles: 'AUTH' },
+  { methods: ['GET'], test: /^\/api\/ecol\/check\//, roles: 'AUTH' },
+  { methods: ['GET'], test: /^\/api\/ecol\/?$/, roles: ['admin'] },
+  // Tentor ratings: learner submits; public read per-tentor; admin reads analytics
+  { methods: ['POST'], test: /^\/api\/tentor-ratings\/?$/, roles: 'AUTH' },
+  { methods: ['GET'], test: /^\/api\/tentor-ratings\/?$/, roles: ['admin'] },
+  // Learning path feedback: any authenticated learner
+  { methods: ['POST'], test: /^\/api\/learning-path-feedback\/?$/, roles: 'AUTH' },
+  // Platform feedback: learner submits; admin reads
+  { methods: ['POST'], test: /^\/api\/feedback\/?$/, roles: 'AUTH' },
+  { methods: ['GET'], test: /^\/api\/feedback\/?$/, roles: ['admin'] },
```

---

## Architecture Diagram

```mermaid
erDiagram
    users ||--o{ tentor_ratings : "rates as learner"
    users ||--o{ tentor_ratings : "rated as tentor"
    users ||--o{ ecol_submissions : "submits"
    users ||--o{ learning_path_feedback : "submits"
    users ||--o{ platform_feedback : "submits"
    users ||--o{ support_tickets : "creates"
    courses ||--o{ tentor_ratings : "context"
    courses ||--o{ ecol_submissions : "evaluated"
    learning_paths ||--o{ ecol_submissions : "evaluated"
    learning_paths ||--o{ learning_path_feedback : "feedback for"
    certificates ||--|| ecol_submissions : "gated by"

    support_tickets {
        varchar id PK
        varchar userId
        varchar category "NEW: GENERAL|TECHNICAL|PAYMENT|COURSE|ACCOUNT"
        varchar channel "NEW: TICKET|WHATSAPP|EMAIL|ARTICLE"
        varchar assignedTo "NEW: admin userId"
        varchar closedAt "NEW: ISO timestamp"
    }

    tentor_ratings {
        varchar id PK
        varchar tentorId FK
        varchar learnerId FK
        varchar courseId FK
        int rating "1-5"
        int teachingSkill "1-5"
        int communication "1-5"
        int helpfulness "1-5"
        varchar status
    }

    ecol_submissions {
        varchar id PK
        varchar learnerId FK
        varchar courseId FK
        varchar learningPathId FK
        int overallRating "1-5"
        int contentQuality "1-5"
        int instructorRating "1-5"
        int platformExperience "1-5"
        text suggestions
    }

    learning_path_feedback {
        varchar id PK
        varchar learningPathId FK
        varchar learnerId FK
        int rating "1-5"
        varchar difficulty
        boolean wouldRecommend
    }

    platform_feedback {
        varchar id PK
        varchar userId FK
        varchar category
        int rating "1-5"
        text feedbackText
        varchar status
    }
```

---

## Data Flow: ECOL → Certificate Gate

```mermaid
sequenceDiagram
    participant L as Learner
    participant FE as Frontend
    participant API as Backend API
    participant DB as PostgreSQL

    L->>FE: Completes all course modules
    FE->>API: POST /api/courses/:id/modules/:mid/complete
    API->>DB: Mark module complete
    API-->>FE: { courseCompleted: true, certificateGenerated: true }
    FE->>FE: Show "Download Certificate" button

    L->>FE: Clicks "Download Certificate"
    FE->>API: GET /api/certificates/:certId/render
    API->>DB: SELECT FROM ecol_submissions WHERE learnerId=? AND courseId=?
    alt ECOL not submitted
        API-->>FE: 403 { code: "ECOL_REQUIRED" }
        FE->>FE: Redirect to ECOL form
        L->>FE: Fills ECOL survey
        FE->>API: POST /api/ecol
        API->>DB: INSERT INTO ecol_submissions
        API-->>FE: { success: true }
        FE->>API: GET /api/certificates/:certId/render (retry)
        API-->>FE: Certificate HTML
    else ECOL already submitted
        API-->>FE: Certificate HTML
    end
```

---

## File Change Summary

| File | Action | Description |
|:---|:---|:---|
| [`server/db/init.ts`](file:///D:/1.%20ASET%20JAGOAI/2.%20VIBE%20CODED/jagoaischool/server/db/init.ts) | MODIFY | Add 4 new `CREATE TABLE` statements + 4 `ALTER TABLE` for `support_tickets`. Bump `SCHEMA_VERSION` to 4. |
| `server/routes/feedback.routes.ts` | **NEW** | All ECOL, tentor-rating, learning-path feedback, and platform feedback API endpoints. |
| [`server/routes/certificates.routes.ts`](file:///D:/1.%20ASET%20JAGOAI/2.%20VIBE%20CODED/jagoaischool/server/routes/certificates.routes.ts) | MODIFY | Add ECOL check in `GET /api/certificates/:id/render`. |
| [`server/index.ts`](file:///D:/1.%20ASET%20JAGOAI/2.%20VIBE%20CODED/jagoaischool/server/index.ts) | MODIFY | Import and mount `feedbackRoutes`. |
| [`server/middleware/authorize.ts`](file:///D:/1.%20ASET%20JAGOAI/2.%20VIBE%20CODED/jagoaischool/server/middleware/authorize.ts) | MODIFY | Add RBAC rules for new `/api/ecol`, `/api/tentor-ratings`, `/api/feedback`, `/api/learning-path-feedback` endpoints. |

---

## Verification Plan

### Automated Tests

```bash
# 1. Start the database
cd "D:\1. ASET JAGOAI\2. VIBE CODED\jagoaischool"
docker-compose up -d

# 2. Start the backend server
npm run dev

# 3. Verify all new tables were created
# Connect to PostgreSQL and check:
docker exec -it jagoaischool-db-1 psql -U postgres -d jago_ai_school -c "\dt"
# Expected: tentor_ratings, ecol_submissions, learning_path_feedback, platform_feedback tables exist

# 4. Verify new columns on support_tickets
docker exec -it jagoaischool-db-1 psql -U postgres -d jago_ai_school -c "\d support_tickets"
# Expected: category, channel, assignedTo, closedAt columns exist
```

### Manual Verification

1. **API Smoke Tests** — Use curl or Postman to hit each new endpoint:
   - `POST /api/ecol` with valid data → 201
   - `GET /api/ecol/check/:courseId` → `{ submitted: true/false }`
   - `POST /api/tentor-ratings` → 201
   - `GET /api/tentor-ratings/:tentorId` → array
   - `GET /api/tentor-ratings` (as admin) → aggregated analytics
   - `POST /api/learning-path-feedback` → 201
   - `POST /api/feedback` → 201
   - `GET /api/feedback` (as admin) → array

2. **ECOL Gate** — Try `GET /api/certificates/:id/render` as a learner who hasn't submitted ECOL → expect 403 with `code: "ECOL_REQUIRED"`.

3. **Auth Check** — Try hitting admin-only `GET /api/ecol` as a learner → expect 403.

4. **No Regressions** — Existing support ticket flow (`POST /api/support`, `GET /api/support/all`) must still work unchanged.
