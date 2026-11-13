# Phase 1 Handoff Summary — For Next Agent

**Author:** Darren's Antigravity Agent  
**Date:** 2026-08-03  
**Project:** JagoAI School (`D:\1. ASET JAGOAI\2. VIBE CODED\jagoaischool`)  
**Module Owner:** Darren — Feedback, Complain & Rating

---

## Context

Darren's jobdesk is the **Feedback, Complain & Rating** module for JagoAI School. The work is split into 4 phases. **Phase 1 (Core System & Database) is DONE.** Phases 2–4 remain.

The full phase breakdown files are stored at:  
📁 `D:\1. ASET JAGOAI\10. AGENT\ANTIGRAVITY\`

---

## Tech Stack (Quick Reference)

| Layer | Technology |
|:---|:---|
| Frontend | React 18 + TypeScript, Vite 6, Tailwind CSS v4, React Router v7, Framer Motion |
| Backend | Express.js + TypeScript (run via `tsx`) |
| Database | PostgreSQL 16 (Docker, port `5434`, user `jagoai`, db `jago_ai_school`) |
| ORM | **None** — raw SQL via custom `PgCompatPool` wrapper (uses `?` placeholders, auto-converted to `$1, $2...`) |
| Auth | Cookie-based sessions, RBAC via `server/middleware/authorize.ts` |
| ID Gen | `genId()` from `server/lib/ids.ts` |
| Routing Pattern | Admin uses tab-based state (`activeTab`), NOT React Router sub-routes |

---

## What Phase 1 Built (COMPLETED ✅)

### New Database Tables (4)

| Table | Purpose | Key Columns |
|:---|:---|:---|
| `tentor_ratings` | Rate individual tentors with sub-dimensions | `tentorId`, `learnerId`, `courseId`, `rating` (1-5), `teachingSkill`, `communication`, `helpfulness`, `status` |
| `ecol_submissions` | End-of-Course/Learning feedback, **gates certificate download** | `learnerId`, `courseId`, `learningPathId`, `overallRating`, `contentQuality`, `instructorRating`, `platformExperience`, `suggestions`, `surveyData` (JSON) |
| `learning_path_feedback` | Feedback for learning paths | `learningPathId`, `learnerId`, `rating`, `feedbackText`, `difficulty`, `wouldRecommend` |
| `platform_feedback` | General platform feedback | `userId`, `category`, `rating`, `feedbackText`, `status`, `adminReply` |

### Extended Existing Table

`support_tickets` — Added 4 new columns:
- `category` (VARCHAR 50, default `'GENERAL'`) — `GENERAL`, `TECHNICAL`, `PAYMENT`, `COURSE`, `ACCOUNT`
- `channel` (VARCHAR 30, default `'TICKET'`) — `TICKET`, `WHATSAPP`, `EMAIL`, `ARTICLE`
- `assignedTo` (VARCHAR 255) — admin userId
- `closedAt` (VARCHAR 50) — ISO timestamp

### New API Endpoints (12 total)

All defined in `server/routes/feedback.routes.ts`:

| Endpoint | Method | Auth | Description |
|:---|:---|:---|:---|
| `/api/ecol` | POST | Any user | Submit ECOL feedback |
| `/api/ecol/check/:courseId` | GET | Any user | Check if ECOL submitted |
| `/api/ecol` | GET | Admin | List all ECOL submissions |
| `/api/tentor-ratings` | POST | Any user | Rate a tentor |
| `/api/tentor-ratings/:tentorId` | GET | Public | Ratings for a specific tentor |
| `/api/tentor-ratings` | GET | Admin | Aggregated tentor analytics |
| `/api/tentor-ratings/:id` | PUT | Admin | Moderate a rating |
| `/api/learning-path-feedback` | POST | Any user | Submit LP feedback |
| `/api/learning-path-feedback` | GET | Admin | List all LP feedback |
| `/api/feedback` | POST | Any user | Submit platform feedback |
| `/api/feedback` | GET | Admin | List all platform feedback |
| `/api/feedback/:id` | PUT | Admin | Reply to feedback |

### ECOL Certificate Gate

In `server/routes/certificates.routes.ts`, the `GET /api/certificates/:id/render` endpoint now checks if the requesting learner has submitted ECOL before allowing download. Returns:
```json
{ "error": "...", "code": "ECOL_REQUIRED", "courseId": "..." }
```
Admins bypass this check.

### RBAC Rules

16 new rules added to `server/middleware/authorize.ts` under the comment `Feedback, Complain & Rating module`.

---

## Files Changed in Phase 1

| File | Action |
|:---|:---|
| `server/routes/feedback.routes.ts` | **CREATED** (270 lines) |
| `server/db/init.ts` | MODIFIED — 4 new tables, 4 ALTER TABLE, SCHEMA_VERSION 3→4 |
| `server/routes/certificates.routes.ts` | MODIFIED — ECOL gate (+16 lines) |
| `server/index.ts` | MODIFIED — import + mount feedbackRoutes |
| `server/middleware/authorize.ts` | MODIFIED — 16 RBAC rules |

---

## What Remains (Phases 2–4)

### Phase 2: Complain System UI
> Full breakdown: `D:\1. ASET JAGOAI\10. AGENT\ANTIGRAVITY\phase_2_complain_system.md`

- **Ticket UI** — Extend `src/admin/pages/Support.tsx` to show `category` and `channel` columns. Build learner-side ticket form with category picker.
- **WhatsApp** — Add a WhatsApp link/button in the support section (configure WA number).
- **Email** — Email integration for complaints (nodemailer is already set up in `server/lib/email.ts`).
- **Article/FAQ** — Help center article section to deflect common issues.

### Phase 3: Rating & Feedback UI
> Full breakdown: `D:\1. ASET JAGOAI\10. AGENT\ANTIGRAVITY\phase_3_rating_feedback.md`

- **Rating UI** — Build star-rating component for tentors (the API is ready).
- **Rating Tentor** — Add tentor rating form after course completion.
- **Feedback Course / Learning Path** — Forms for course and LP feedback.
- **ECOL Form** — Build the ECOL survey form that pops up when `code: "ECOL_REQUIRED"` is returned from certificate download. Must POST to `/api/ecol`.

### Phase 4: Admin Analytics & Dashboard
> Full breakdown: `D:\1. ASET JAGOAI\10. AGENT\ANTIGRAVITY\phase_4_admin_analytics.md`

- **Analisis Rating di Admin** — Admin dashboard page to view/filter all ratings (APIs ready: `GET /api/tentor-ratings`, `GET /api/feedback`, `GET /api/learning-path-feedback`).
- **Analisis Mentor Masuk di Tentor** — Tentor performance analytics view using `GET /api/tentor-ratings` aggregated data.

---

## Key Architecture Notes for Next Agent

1. **Admin pages use tab-based routing**, NOT React Router. To add a new admin page:
   - Create component in `src/admin/pages/`
   - Import it in `src/admin/AdminApp.tsx`
   - Add a case in the `renderContent()` switch
   - Add sidebar entry in `src/admin/components/layout/Sidebar.tsx`

2. **The DB pool uses `?` placeholders** (MySQL style) — the `PgCompatPool` shim auto-converts to `$1, $2...` for PostgreSQL.

3. **Existing components to reuse:**
   - `src/shared/ui/` — Button, Modal, DataTable, ConfirmModal
   - `src/admin/components/NotificationProvider.tsx` — toast notifications
   - `cn()` utility from `src/shared/lib/utils.ts` for Tailwind class merging
   - `Symbol` component from `src/shared/ui/Symbol.tsx` for Material icons

4. **i18n** — The app supports Indonesian (`id`) and English (`en`). Translation files are in `src/locales/`. New strings should be added to `admin.json` and `learner.json`.

5. **Start dev server**: `npm run dev` (runs both Vite on :3000 and Express on :3005 concurrently).
