# Mentoring Module — Implementation Plan

> **For Hermes:** Execute phase by phase. Each phase has its own verification gate.
> **Goal:** Complete the 5 remaining gaps in the 1-on-1 Mentoring/Consultation system.
> **Source branch:** `afdikk` (Ega's work) — full backend + learner/tentor UI already built.
> **Target:** User to decide: merge afdikk into darren, or work directly on afdikk.

**Architecture:** React 19 + Vite + TS + Tailwind v4 frontend. Express + PostgreSQL 16 (Docker, port 5434) backend via PgCompatPool (`?` → `$1` translation). Three role SPAs: admin, learner, tentor — all tab-based (state-driven `activeTab`, not React Router).

**Critical difference from develop/darren:** The `afdikk` branch uses **PostgreSQL** while develop/darren use **MySQL**. The `PgCompatPool` wrapper translates MySQL-style `?` placeholders to Postgres-style `$1`. Tools like `genId()`, `runOnce()`, `formatBackendError()` are shared between both DB backends.

---

## Phase 0: Branch Strategy & Verification (prerequisite)

**Objective:** Decide where to work and verify the afdikk codebase actually runs.

### Task 0.1: Determine target branch
The user needs to choose:
- **Option A:** Merge `afdikk` into `darren` (keeps all work on one branch, but mixes MySQL + PostgreSQL codebases — likely chaotic)
- **Option B:** Work directly on `afdikk` (clean, isolated, no DB conflicts)
- **Option C:** Create a new branch from `afdikk` (safest — keeps afdikk clean as reference)

### Task 0.2: Verify afdikk branch runs
- Checkout `afdikk`, run `npm run dev`, confirm port 3000 + 3005 start without crash
- Verify `consultation_slots` and `consultations` tables exist in Docker PostgreSQL
- Hit `GET /api/mentors` — confirm 200 with mentor data
- Hit `GET /api/tentor/slots` — confirm tentor auth works
- Run `npx tsc --noEmit` — note any new TS errors

### Task 0.3: Verify all claimed features exist on disk
- `src/learner/pages/mentoring/Mentoring.tsx` — exists, renders mentor list
- `src/learner/pages/mentoring/MentorDetail.tsx` — exists, renders booking form
- `src/tentor/ConsultationSchedule.tsx` — exists, renders schedule management
- `src/tentor/MentorCalendar.tsx` — exists, renders weekly calendar
- `src/tentor/SetAvailabilityModal.tsx` — exists, renders availability modal
- `server/routes/mentoring.routes.ts` — exists, 481 lines, all 11 endpoints
- `server/lib/consultationStatus.ts` — exists, state machine enforced
- `server/lib/meetingLink.ts` — exists, auto-generates meet links

**Gate:** All verifications pass → proceed to Phase 1. If anything fails, fix first.

---

## Phase 1 (HIGH): Admin Mentor Approval Flow

**Objective:** Build the admin UI and backend endpoint to approve/reject users who've applied to become mentors (`PENDING_MENTOR` status).

**Current state:**
- `POST /api/mentors/register` works — sets user to `PENDING_MENTOR`, notifies admins
- Missing: `PUT /api/admin/mentors/:id/approve` backend endpoint
- Missing: Admin UI page showing pending mentors with approve/reject buttons

### Task 1.1: Backend — `PUT /api/admin/mentors/:id/approve`

**File:** `server/routes/mentoring.routes.ts` (append new route)

```typescript
// PUT /api/admin/mentors/:id/approve — ADMIN approve/reject mentor application
router.put('/api/admin/mentors/:id/approve', async (req, res) => {
  try {
    const user = (req as any).user;
    if (!user || user.role !== 'admin') return res.status(403).json({ error: 'Admin only.' });
    const { id } = req.params;
    const { action } = req.body; // 'APPROVE' | 'REJECT'
    if (!['APPROVE', 'REJECT'].includes(action)) return res.status(400).json({ error: 'action must be APPROVE or REJECT' });

    if (action === 'APPROVE') {
      await pool.query("UPDATE users SET status = 'ACTIVE', role = 'tentor' WHERE id = ? AND status = 'PENDING_MENTOR'", [id]);
    } else {
      await pool.query("UPDATE users SET status = 'ACTIVE' WHERE id = ? AND status = 'PENDING_MENTOR'", [id]);
      // Optionally seed notification to the rejected user
    }
    res.json({ success: true, action });
  } catch (error: any) {
    res.status(500).json({ error: formatBackendError(error) });
  }
});
```

### Task 1.2: Backend — `GET /api/admin/pending-mentors`

**File:** `server/routes/mentoring.routes.ts` (append)

```typescript
// GET /api/admin/pending-mentors — ADMIN list pending mentor applications
router.get('/api/admin/pending-mentors', async (req, res) => {
  try {
    const user = (req as any).user;
    if (!user || user.role !== 'admin') return res.status(403).json({ error: 'Admin only.' });
    const [rows] = await pool.query(
      "SELECT id, name, email, bio, expertise, cvUrl, createdAt FROM users WHERE status = 'PENDING_MENTOR' ORDER BY createdAt DESC"
    );
    res.json(rows);
  } catch (error: any) {
    res.status(500).json({ error: formatBackendError(error) });
  }
});
```

### Task 1.3: Frontend — Admin `MentorApproval.tsx` page

**Create:** `src/admin/pages/MentorApproval.tsx`

What it contains:
- Hero banner: "Persetujuan Mentor" / "Mentor Approvals"
- Table: Name, Email, Bio, Expertise, CV link, Applied date, Approve/Reject buttons
- Approve button: `PUT /api/admin/mentors/:id/approve` with `{ action: 'APPROVE' }`
- Reject button: same endpoint with `{ action: 'REJECT' }`
- After action: remove row from list (or show status)
- Empty state: "Tidak ada mentor yang menunggu persetujuan"
- All design.md Section 7 compliant

### Task 1.4: Wire up — Admin route + sidebar

**Modify:** `src/admin/AdminApp.tsx`
- Import `MentorApproval`
- Add `case 'mentor-approval': return <MentorApproval />;`

**Modify:** `src/admin/components/layout/Sidebar.tsx`
- Add sidebar item: icon = user-check or similar, label "Persetujuan Mentor" / "Mentor Approvals"
- Add fallback label

**Gate:** `npx tsc --noEmit` → exit 0. Login as admin, navigate to Mentor Approvals tab, approve/reject a pending mentor.

---

## Phase 2 (HIGH): Learner Consultation History Page

**Objective:** Build a dedicated UI page so learners can see their past/upcoming consultation bookings, rate completed sessions, and read mentor notes.

**Current state:**
- `GET /api/users/:userId/consultations` backend exists and works
- `PUT /api/consultations/:id/rating` backend exists and works
- `GET /api/consultations/:id/notes` backend exists and works
- Missing: UI page for learner to see their own bookings

### Task 2.1: Learner `ConsultationHistory.tsx` page

**Create:** `src/learner/pages/mentoring/ConsultationHistory.tsx`

What it contains:
- Hero banner: "Konsultasi Saya" / "My Consultations"
- Section: "Mendatang" / "Upcoming" — filter `SCHEDULED` + `APPROVED` sessions
- Section: "Riwayat" / "History" — filter `COMPLETED` + `CANCELLED` + `DECLINED` sessions
- Each session card shows: mentor name, topic, date + time, duration, price, status badge, meeting link (if APPROVED)
- COMPLETED sessions: show "Beri Rating" button → opens RatingModal
- COMPLETED sessions: show "Catatan Mentor" button → shows mentorNotes in expandable section
- CANCELLED sessions: show cancel reason
- Empty state for both sections
- Bilingual (useTranslation('learner'))

### Task 2.2: Learner Rating Modal (inline in ConsultationHistory or shared)

**Create or extend:** Rating modal inside `ConsultationHistory.tsx` (or `src/learner/components/ratings/ConsultationRatingModal.tsx`)

- Star rating 1-5 + feedback textarea
- Calls `PUT /api/consultations/:id/rating` with `{ stars, feedback }`
- After submit: update the session card to show the submitted rating

### Task 2.3: Wire up — Learner route + sidebar

**Modify:** `src/learner/LearnerApp.tsx`
- Import `ConsultationHistory`
- Add `'ConsultationHistory'` to Tab type union
- Add route: `{activeTab === 'ConsultationHistory' && <ConsultationHistory />}`

**Modify:** `src/learner/components/layout/Sidebar.tsx`
- Import an icon (e.g. Calendar or Clock from lucide)
- Add sidebar item: label "Konsultasi Saya" / "My Consultations"

**Gate:** `npx tsc --noEmit` → exit 0. Login as learner, navigate to My Consultations, verify bookings display.

---

## Phase 3 (MEDIUM): Price Range Filter on Mentor Browse

**Objective:** Add min/max price filter to the mentor browse page so learners can filter by session fee.

**Current state:**
- `GET /api/mentors` returns `sessionFee` in each mentor object
- `Mentoring.tsx` already has search + expertise filter + sort dropdown
- Missing: price range input

### Task 3.1: Add price filter UI + logic

**Modify:** `src/learner/pages/mentoring/Mentoring.tsx`

Changes:
- Add `priceMin` and `priceMax` state (number, default empty)
- Add two number inputs (min/max) in the filter bar, placeholder "Min Rp" / "Max Rp"
- Filter logic: `mentors.filter(m => (!priceMin || m.sessionFee >= priceMin) && (!priceMax || m.sessionFee <= priceMax))`
- Apply filter AFTER expertise + search filters
- Design system compliant: `rounded`, `border-slate-200`, `text-sm`

**Gate:** `npx tsc --noEmit` → exit 0. Browse mentors, set price range, verify filtered results.

---

## Phase 4 (MEDIUM): Tentor Public Profile Editor

**Objective:** Add UI for tentors to edit their public-facing profile (bio, expertise tags, profile picture) — fields that appear on the learner's mentor browse card.

**Current state:**
- `PUT /api/users/:id/profile` exists in `learnerProfile.routes.ts` — may partially handle this
- `users` table has `bio`, `expertise`, `cvUrl`, `avatar` columns
- Missing: dedicated tentor UI for editing these fields

### Task 4.1: Backend — verify/extend profile update endpoint

**Check:** `server/routes/learnerProfile.routes.ts` → `PUT /api/users/:id/profile`
- Verify it accepts `bio`, `expertise`, `avatar` fields
- If not, extend it to handle these fields
- Ensure tentor role can access this endpoint

### Task 4.2: Frontend — Tentor profile edit section

**Create or modify:** `src/tentor/` — could be a new tab or a section inside existing Settings tab

What it contains:
- Form fields: Bio (textarea), Expertise (comma-separated tags input or text), Profile Picture (upload or URL)
- Save button → PUT /api/users/:id/profile
- Preview card showing how the mentor card will look to learners (live preview)
- Design.md Section 7 compliant

### Task 4.3: Wire up — Tentor route

**Check:** `src/tentor/TentorApp.tsx` for existing settings/profile tab
- If a settings tab exists, add the profile editor there
- If not, add a new `'profile'` tab with sidebar item

**Gate:** `npx tsc --noEmit` → exit 0. Login as tentor, edit bio/expertise, verify changes reflect on mentor browse page.

---

## Phase 5 (LOW): Admin Consultation Overview

**Objective:** Add an admin tab showing all consultations across the platform, with search by learner/mentor name.

**Current state:**
- No admin-facing consultation endpoints or UI exist
- `consultations` table has all session data

### Task 5.1: Backend — `GET /api/admin/consultations`

**File:** `server/routes/mentoring.routes.ts` (append)

```typescript
// GET /api/admin/consultations — ADMIN view all consultations
router.get('/api/admin/consultations', async (req, res) => {
  try {
    const user = (req as any).user;
    if (!user || user.role !== 'admin') return res.status(403).json({ error: 'Admin only.' });
    const { search } = req.query;
    let query = 'SELECT * FROM consultations';
    const params: any[] = [];
    if (search) {
      query += ' WHERE studentName ILIKE ? OR targetName ILIKE ?';
      params.push(`%${search}%`, `%${search}%`);
    }
    query += ' ORDER BY createdAt DESC LIMIT 200';
    const [rows] = await pool.query(query, params);
    res.json(rows);
  } catch (error: any) {
    res.status(500).json({ error: formatBackendError(error) });
  }
});
```

### Task 5.2: Frontend — Admin `ConsultationOversight.tsx` page

**Create:** `src/admin/pages/ConsultationOversight.tsx`

What it contains:
- Hero banner: "Pantauan Konsultasi" / "Consultation Oversight"
- Search bar: search by learner or mentor name
- Table columns: Learner name, Mentor name, Topic, Date, Duration, Price, Status, Meeting Link
- Status filter tabs: ALL, SCHEDULED, APPROVED, COMPLETED, CANCELLED, DECLINED
- Minimal design — read-only view, no edit capability (admin oversight only)

### Task 5.3: Wire up — Admin route + sidebar

**Modify:** `src/admin/AdminApp.tsx`
- Import `ConsultationOversight`
- Add `case 'consultation-oversight': return <ConsultationOversight />;`

**Modify:** `src/admin/components/layout/Sidebar.tsx`
- Add sidebar item: icon Eye or BarChart, label "Pantauan Konsultasi" / "Consultations"
- Add fallback label

**Gate:** `npx tsc --noEmit` → exit 0. Login as admin, view all consultations, search by name.

---

## Summary: Phase Order & Dependencies

```
Phase 0: Branch Strategy + Verification  ← PREREQUISITE (must run first)
    │
    ├─→ Phase 1: Admin Mentor Approval    ← independent
    ├─→ Phase 2: Learner History          ← independent
    ├─→ Phase 3: Price Filter             ← independent (UI-only, no backend)
    ├─→ Phase 4: Tentor Profile Editor    ← independent
    └─→ Phase 5: Admin Consultation View  ← independent
```

No phase depends on another. Phases 1-2 are HIGH priority, 3-4 MEDIUM, 5 LOW.

**Estimated effort:** ~15-20 minutes per phase (backend ~5 min, frontend ~10 min, wire-up ~5 min).

---

## Open Decision for User

**Which branch do we work from?** The mentoring code is on `afdikk` with PostgreSQL. Our feedback code is on `darren` with MySQL.

Options:
1. **Work on `afdikk` directly** — cleanest, but feedback module won't be present
2. **Create new branch from `afdikk`** — safest, name it something like `darren-mentoring`
3. **Merge afdikk into darren** — gets both features on one branch, but merges two different DB backends (MySQL + PostgreSQL tables) which will likely cause runtime errors

What do you prefer?
