# Phase 3 Implementation Plan — Rating & Feedback UI

**Author:** Darren's Freebuff Agent
**Date:** 2026-08-03
**Project:** JagoAI School (`D:\1. ASET JAGOAI\2. VIBE CODED\jagoaischool`)
**Module:** Feedback, Complain & Rating — Phase 3 of 4 (Phase 1 ✅, Phase 2 ✅)

> ⚠️ **READ FIRST — this plan is for review.** No code has been changed yet. The user reviews this document and grants permission before implementation begins.

---

## 1. Current State (verified in the live codebase & DB)

| Layer | Status |
|:---|:---|
| Backend APIs | ✅ **All 12 endpoints ready** in `server/routes/feedback.routes.ts` (built in Phase 1) |
| ECOL server gate | ✅ Exists — `GET /api/certificates/:id/render` returns `{ code: 'ECOL_REQUIRED', courseId }` when the owner hasn't submitted ECOL |
| **Live DB tables** | ❌ **MISSING — `ecol_submissions`, `tentor_ratings`, `learning_path_feedback`, `platform_feedback` do NOT exist** in the running PostgreSQL (only `support_tickets` exists, from Phase 2's manual ALTERs) |
| Learner certificate UI | ❌ **No learner-facing course certificate download exists.** Certificates are auto-generated on course completion (`server/lib/moduleCompletion.ts` returns `certificateGenerated` + `certId`) but learners have no button to view/download them |
| Reusable UI | `Symbol` icons, `FormFields.tsx` (`ModernInput/Select/Textarea`), `PageHeaderBanner`, `html2canvas`+`jsPDF` deps (used by Events cert download), learner modal patterns in `community/` pages. Star buttons exist **inline** in `CourseDetail.tsx` + admin `Reviews.tsx` — but **no shared `StarRating` component** |
| Course reviews | ⚠️ A **separate** pre-existing system (`course_reviews` + `/api/reviews`) already gives learners a 5-star + text review form in `CourseDetail`. The new Phase-1 `tentor_ratings` / `ecol_submissions` are different tables |

### ⚠️ Root cause of the missing tables (same as Phase 2)
`initDb()` in `server/db/init.ts` records `__schema_version__ = 4` in `schema_migrations` and **skips the whole DDL replay** on boot — so the Phase-1 `CREATE TABLE` statements for the 4 feedback tables were never applied to the running DB. Any POST to `/api/ecol` etc. would 500 right now.

---

## 2. Scope (from the Phase 3 breakdown)

The breakdown lists 4 tasks. My planned scope:

1. **Reusable Star Rating component** (the breakdown's "Rating (General)")
2. **ECOL Integration + Certificate unlock** (the breakdown's "ECOL Integration" — highest priority, gating logic)
3. **Tentor Rating** ("Rating Tentor")
4. **Feedback Course / Learning Path** ("Feedback Course / Learning Path")
5. *(deferred to Phase 4)* Admin analytics dashboards for all of the above

**Out-of-scope decisions I made (flag if you disagree):**
- **No admin UI in Phase 3.** The breakdown's Phase 4 is explicitly "Admin Analytics & Dashboard". Phase 3 stays learner-facing.
- **No new backend endpoints.** Phase 1 built everything; Phase 3 is pure frontend + one live-DB migration + the certificate download UI that's currently missing.
- **Platform feedback (`/api/feedback`)** gets a small entry point only (it's not in the Phase-3 breakdown explicitly, and Phase 4 covers its admin side).

---

## 3. Task Breakdown

### Task A — Live DB migration (⚠️ CRITICAL, do first)
The 4 tables must exist before any UI works.
- Apply the exact `CREATE TABLE IF NOT EXISTS` statements from `server/db/init.ts` (the Phase-1 block) directly to the running DB via `docker exec jagoai_postgres psql ...`
- Then run `npm run gen:column-case` so the new columns (e.g. `overallRating`, `contentQuality`, `surveyData`, `submittedAt`, `teachingSkill`, `wouldRecommend`) return proper camelCase keys (Phase-2 lesson — MEMORY.md warns otherwise they silently return `undefined`)
- Verify with `\d ecol_submissions` + a dry-run POST

### Task B — Shared `StarRating` component
- **Create `src/shared/ui/StarRating.tsx`** — controlled 5-star input (`value`, `onChange`, `size`, optional `readOnly`) using `Symbol` `star` + `fill`, with hover preview + keyboard-friendly buttons. Reuses the exact styling pattern already in `CourseDetail.tsx` so it looks native.
- Use it in the ECOL form, tentor rating form, and LP feedback form.

### Task C — ECOL + Certificate unlock (core of this phase)
**Problem:** the gate is server-side but there's no learner trigger. Fix:
1. **Learner certificate surface** — in `src/learner/pages/courses/CourseDetail.tsx`, when the course is 100% complete, show a **"Sertifikat" card** (download icon + button). It calls `GET /api/users/:id/certificates` (`learnerProfile.routes.ts:412` exists) to find the cert for this course; if found, calls `GET /api/certificates/:id/render` (reusing the Events.tsx iframe + html2canvas + jsPDF download pattern).
2. **ECOL modal** — on `{ code: 'ECOL_REQUIRED' }`, open a modal ("Evaluasi Akhir Kursus") with:
   - Star ratings: overall, content quality, instructor, platform experience
   - Textarea: feedbackText + suggestions
   - Optional `surveyData` checkboxes (e.g. what to improve)
   - POST → `/api/ecol` → on success re-trigger the certificate download
3. **New file:** `src/learner/components/ecol/EcolModal.tsx` (modal + form; reuses community-style `fixed inset-0` modal + `StarRating` + `FormFields`).

### Task D — Tentor Rating UI
- **Reusable form:** `src/learner/components/ratings/TentorRatingForm.tsx` — stars for overall + 3 sub-dimensions (teachingSkill, communication, helpfulness) + review text. POST → `/api/tentor-ratings`.
- **Entry points:**
  1. In `CourseDetail.tsx` mentor card (the `mentorName`/`mentorImage` block) — "Nilai Tentor" button opens the form with `tentorId` = mentor of this course.
  2. On **course completion** — in the completion toast/flow (`CoursePlayer.tsx` `handleCompleteModule` already receives `courseCompleted`; surface a "Nilai Tentor & Isi ECOL" prompt).
- **Read path (nice-to-have):** show the tentor's average from `GET /api/tentor-ratings/:tentorId` on the mentor card.

### Task E — Learning Path Feedback
- In `src/learner/pages/learningPaths/LearningPaths.tsx` — for enrolled paths, add a **"Beri Feedback"** button → modal with `StarRating` + difficulty select + "would you recommend" toggle + textarea. POST → `/api/learning-path-feedback`.
- New file: `src/learner/components/ratings/LearningPathFeedbackModal.tsx`.

### Task F — Platform Feedback (small)
- Add a **"Feedback"** action in the learner header/settings area (small modal, category select + rating + textarea) → POST `/api/feedback`. New file: `src/learner/components/ratings/PlatformFeedbackModal.tsx`.

### Task G — i18n (id + en)
- New top-level blocks in `src/locales/{id,en}/learner.json`: `ecol`, `tentorRating`, `learningPathFeedback`, `platformFeedback`, plus a few `courseDetail` cert-download keys.
- **Lesson from Phase 2:** blocks must be **top-level** (they previously landed inside `auth` and broke rendering — we'll validate key coverage with a script like we did).

### Task H — Wiring
- `LearnerApp.tsx` / `Sidebar.tsx` / `Header.tsx` only if we add a new tab — **default plan: no new tab**; all features live inside existing pages (CourseDetail, CoursePlayer, LearningPaths, Settings). Simpler, matches "as few changes as possible".

---

## 4. Files Changed (planned)

| File | Action |
|:---|:---|
| Live DB | `docker exec` CREATE TABLE × 4 + `npm run gen:column-case` (no repo file change for DB) |
| `src/shared/ui/StarRating.tsx` | **CREATE** — reusable rating input |
| `src/learner/components/ecol/EcolModal.tsx` | **CREATE** — ECOL survey + certificate re-trigger |
| `src/learner/components/ratings/TentorRatingForm.tsx` | **CREATE** |
| `src/learner/components/ratings/LearningPathFeedbackModal.tsx` | **CREATE** |
| `src/learner/components/ratings/PlatformFeedbackModal.tsx` | **CREATE** |
| `src/learner/pages/courses/CourseDetail.tsx` | MODIFY — cert card + tentor rating entry |
| `src/learner/pages/courses/CoursePlayer.tsx` | MODIFY — completion prompt (ECOL + tentor) |
| `src/learner/pages/learningPaths/LearningPaths.tsx` | MODIFY — LP feedback button |
| `src/locales/{id,en}/learner.json` | MODIFY — new top-level blocks |

---

## 5. Validation Plan

1. **DB:** tables exist (`\d`), column-case map regenerated, dry-run POST `/api/ecol` → 201.
2. **Typecheck:** `npm run lint` — confirm **0 errors in my files** (96 pre-existing `community/` errors are documented, unchanged).
3. **i18n:** script-check that every `t('learner:ecol.*')` etc. key used in JSX exists in both locale files (reuse the Phase-2 script approach).
4. **End-to-end (curl):** learner login → `GET /api/users/:id/certificates` → `GET /api/certificates/:id/render` expect `ECOL_REQUIRED` → POST `/api/ecol` → re-render → 200 HTML.
5. **Browser** (best-effort — the browser agent was flaky in Phase 2): verify CourseDetail cert card + ECOL modal render without console errors.

---

## 6. Risks / Notes

- **DB gate:** if tables aren't created first, everything 500s — Task A is non-negotiable and first.
- **Duplicate-feedback UX:** `POST /api/ecol` and `POST /api/tentor-ratings` return **409** on duplicates — UI must disable/refetch after success (show "already submitted" state).
- **Course reviews vs ECOL overlap:** `CourseDetail` already has a course-review form. ECOL is the *certificate-gated* survey — they coexist; I will not touch the existing review form.
- **Certificate ownership:** the ECOL gate only fires when `user.id === cert.userId` (admins bypass) — already correct server-side.
- **Learner may have no cert yet:** if `GET /api/users/:id/certificates` returns none for a completed course (cert generation is a separate flow), the cert card should show a friendly "sertifikat sedang diproses" state rather than an error.

---

## 7. Suggested Order of Execution

1. Task A (DB) → 2. Task B (StarRating) → 3. Task C (ECOL + cert) → 4. Task D (tentor) → 5. Task E (LP) → 6. Task F (platform) → 7. Task G (i18n) → 8. Validation → 9. Code review

---

*Review me! Approve to start, or tell me what to adjust (scope, entry points, whether to add a "Sertifikat Saya" tab, etc.).*
