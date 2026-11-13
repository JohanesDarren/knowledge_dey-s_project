# 🏁 JagoAI School — Feedback, Complain & Rating Module
## Master Summary (Phase 1 → Phase 4) — COMPLETE ✅

| | |
|:---|:---|
| **Author** | Darren's Agents (Antigravity for Phase 1 · Freebuff/Buffy for Phases 2–4) |
| **Date** | 2026-08-03 |
| **Project** | JagoAI School (`D:\1. ASET JAGOAI\2. VIBE CODED\jagoaischool`) |
| **Module** | 4. Feedback, Complain & Rating (Darren's jobdesk) |
| **Status** | ✅ **ALL 4 PHASES COMPLETE & VALIDATED** |
| **Companion docs** | `phase1_handoff_summary.md` (Phase 1) · `progress_report_phase2_3.md` (Phases 2–4 detail) · `phase_3_implementation_plan.md` · `phase_4_implementation_plan.md` · original breakdowns `phase_1..4_*.md` — all in `D:\1. ASET JAGOAI\10. AGENT\{ANTIGRAVITY, FREEBUFF}\` |

---

## 1. What This Module Is

From Darren's jobdesk (JagoAI School whiteboard breakdown): **"4. Feedback, Complain & Rating"** — learners must be able to complain (Ticket/WhatsApp/Email/Article), rate courses & tentors, give feedback on learning paths & the platform, **and must fill an ECOL survey before downloading a certificate**. Admins must be able to read, moderate, and analyze all of it.

The work was planned as 4 phases and **all 4 are done**:

| Phase | Title | Scope | Status |
|:---|:---|:---|:---|
| 1 | Core System & Database | 4 new tables, `support_tickets` extension, 12 API endpoints, ECOL cert gate, 16 RBAC rules | ✅ |
| 2 | Complain System | Learner Support Hub (ticket/WA/email/FAQ) + admin ticket desk + config | ✅ |
| 3 | Rating & Feedback | StarRating, ECOL modal + cert unlock, tentor rating, LP feedback, platform feedback | ✅ |
| 4 | Admin Analytics | 3-tab Analytics dashboard (tentor aggregates + moderation, ECOL, feedback feeds) | ✅ |

**Bottom line:** ~2,850 lines of new code across 10 new files + surgical edits to ~15 existing files, 5 DB tables live, **0 TypeScript errors introduced** (96 total = all pre-existing `community/` folder), certificate-gate + analytics flows proven end-to-end via API tests, one security leak found in code review and fixed.

---

## 2. Tech Stack & Architecture Conventions (⚠️ READ THIS FIRST)

These conventions are **non-negotiable** for any agent touching this codebase — several past bugs came from ignoring them:

| Layer | Technology / Convention |
|:---|:---|
| Frontend | React 18 + TypeScript, Vite 6, Tailwind CSS v4, React Router v7, Framer Motion (`motion/react`), **recharts** (v3.8.1, already installed) |
| Backend | Express.js + TypeScript run via `tsx`; `npm run dev` = concurrently (Vite :3000 + API :3005) |
| Database | PostgreSQL 16 in Docker (port **5434**, user `jagoai`, db `jago_ai_school`); access via `docker exec jagoai_postgres psql -U jagoai -d jago_ai_school -c "..."` |
| ORM | **NONE** — raw SQL through a custom `PgCompatPool` wrapper; **write `?` placeholders** (auto-converted to `$1, $2…`) |
| ID Gen | `genId()` from `server/lib/ids.ts` |
| Admin routing | **Tab-based state (`activeTab` switch in `AdminApp.tsx`)**, NOT React Router sub-routes — add a `case 'analytics'` |
| i18n | `react-i18next`; locale JSON at `src/locales/{id,en}/{admin,learner,common}.json`; **new blocks MUST be top-level** (a nested block renders raw keys — Phase 2 bug) |
| RBAC | URL-pattern policy in `server/middleware/authorize.ts` (`AUTHZ_POLICY` array). **Unlisted paths are PUBLIC** by default; `req.user` is attached by the middleware. New query-param capabilities on public endpoints must be role-gated **inside the handler** |
| Column casing | Server returns camelCase keys via a generated map — **run `npm run gen:column-case` after ANY new table/column** (else keys silently come back `undefined`) |
| Certificates | Server renders certificate HTML (wrapper class `.cert-wrapper`); downloads use iframe + html2canvas + jsPDF (see `src/learner/lib/certificateDownload.ts`, mirrors the Events pattern) |
| DB migrations | `initDb()` skips DDL replay when `__schema_version__` matches → **new tables/columns added to `init.ts` NEVER reach the live DB** unless applied manually via psql or the version is bumped. Always re-verify live tables before wiring UI. |

---

## 3. Phase 1 — Core System & Database ✅ (built by Antigravity agent)

### 3.1 New tables (4) + extended table (1)
| Table | Purpose | Key columns |
|:---|:---|:---|
| `tentor_ratings` | Rate tentors | `tentorId, learnerId, courseId, rating(1-5), teachingSkill, communication, helpfulness, status(PUBLISHED/HIDDEN)` |
| `ecol_submissions` | ECOL survey; **gates cert download** | `learnerId, courseId, learningPathId, overallRating, contentQuality, instructorRating, platformExperience, suggestions, surveyData(TEXT json), submittedAt` + unique `(learnerId, courseId)` |
| `learning_path_feedback` | LP feedback | `learningPathId, learnerId, rating, difficulty(EASY/MEDIUM/HARD), wouldRecommend, feedbackText` |
| `platform_feedback` | Platform feedback | `userId, category, rating, feedbackText, status(NEW/REPLIED), adminReply, adminReplyAt` |
| `support_tickets` (extended) | Complaint tickets | + `category(GENERAL/TECHNICAL/PAYMENT/COURSE/ACCOUNT), channel(TICKET/WHATSAPP/EMAIL/ARTICLE), assignedTo, closedAt` |

### 3.2 ECOL certificate gate
`GET /api/certificates/:id/render` (in `certificates.routes.ts`) checks the learner's ECOL submission first. Blocks with `403 { code: 'ECOL_REQUIRED', courseId }`. **Admins bypass.**

### 3.3 Phase-1 files
| File | Action |
|:---|:---|
| `server/routes/feedback.routes.ts` | CREATED (~270 lines) — all 12 endpoints |
| `server/db/init.ts` | MODIFIED — 4 tables + 4 ALTERs, SCHEMA_VERSION 3→4 |
| `server/routes/certificates.routes.ts` | MODIFIED — ECOL gate |
| `server/index.ts` | MODIFIED — mount feedbackRoutes |
| `server/middleware/authorize.ts` | MODIFIED — 16 RBAC rules |

---

## 4. Phase 2 — Complain System ✅

### Backend (`server/routes/support.routes.ts`, 174 lines)
- `POST /api/support` — validates + stores `category`/`channel`; **notifies all admins** (`notifications` table); **emails support inbox** (SMTP, graceful no-op when unconfigured)
- `GET /api/support` — own tickets · `GET /api/support/all` — admin all tickets
- `PUT /api/support/:id` — `assignedTo`; **auto-sets `closedAt` on RESOLVED** / clears on reopen; **notifies owner** on admin reply
- `GET /api/support/config` — **new public endpoint**: WhatsApp number + support email + categories (no secrets)
- RBAC: explicit `AUTH` rules added for POST/GET `/api/support` (verified 401/403)

### Admin UI
- `src/admin/pages/Support.tsx` (437) — Category & Channel columns + badges, category filter, `assignedTo`/`closedAt`, reply modal context
- `src/admin/pages/Settings.tsx` — "Nomor WhatsApp Dukungan" field (saved to `app_settings`)

### Learner UI — Support Hub (`src/learner/pages/support/Support.tsx`, 580 lines)
Hero banner · **4 channel cards** (Tiket Dukungan / WhatsApp `wa.me` / Email `mailto:` / Tiket Saya) · ticket form (5 categories + priority) · My Tickets tracker (status badges + admin reply + resolved time) · FAQ accordion (5 questions). Wired into `LearnerApp.tsx` + learner `Sidebar.tsx` + `Header.tsx`.

### Phase-2 bug fixed during review
The learner `support` i18n block had landed **inside `auth`** — page would render raw keys. Moved to **top-level** in both languages (71 keys).

---

## 5. Phase 3 — Rating & Feedback ✅

### ⚠️ Critical discovery (fixed first)
The 4 Phase-1 tables **did not exist in the live DB** (schema-version gate: `__schema_version__=4` skips DDL replay). Any POST would have 500'd. **Fix (additive-only):** applied the exact `CREATE TABLE IF NOT EXISTS` + the guarded unique constraint via `docker exec psql`, re-ran `gen:column-case` (211 entries), verified existing tables untouched.

### New components
| Piece | File | Notes |
|:---|:---|:---|
| Shared star input | `src/shared/ui/StarRating.tsx` (71) | Controlled 5-star, hover preview, keyboard a11y, readOnly mode; uses existing `Symbol` icon |
| Cert download helper | `src/learner/lib/certificateDownload.ts` (94) | iframe → html2canvas → jsPDF; surfaces `ECOL_REQUIRED`; `try/finally` iframe cleanup |
| ECOL survey modal | `src/learner/components/ecol/EcolModal.tsx` (271) | 4 star ratings + feedback + suggestions + survey chips; POST `/api/ecol`; 409 duplicate state; auto re-download on success |
| Tentor rating form | `src/learner/components/ratings/TentorRatingForm.tsx` (220) | overall + teaching/communication/helpfulness + review; 409 handling |
| LP feedback modal | `src/learner/components/ratings/LearningPathFeedbackModal.tsx` (231) | stars + difficulty EASY/MEDIUM/HARD + recommend toggle + text |
| Platform feedback modal | `src/learner/components/ratings/PlatformFeedbackModal.tsx` (184) | category chips + rating + required text |

### Wiring
- **CourseDetail.tsx** — certificate card (visible at 100%) → download → on `ECOL_REQUIRED` opens ECOL modal → auto re-download on success. Plus "Nilai Tentor" button on the mentor card (only when `course.mentorId` exists).
- **CoursePlayer.tsx** — course-completion prompt modal offering "Isi ECOL" + "Nilai Tentor".
- **LearningPaths.tsx** — "Beri Feedback" for enrolled paths.
- **Settings.tsx** (learner) — new "Feedback & Dukungan" section.
- **i18n** — new top-level `ecol`, `tentorRating`, `learningPathFeedback`, `platformFeedback` blocks + `courseDetail`/`coursePlayer`/`settings`/`learningPaths` additions (115 keys verified both languages).

### Phase-3 review findings (7, all fixed)
iframe DOM leak → try/finally · unused import removed · ECOL 409 state added · dead `left-6.5` class removed · unmount-safe timeouts in all 4 modals · post-ECOL download failures surfaced · TS union narrowing (`result.ok === false`, not `!result.ok`).

---

## 6. Phase 4 — Admin Analytics ✅

### New page — `src/admin/pages/Analytics.tsx` (719 lines)
Wired as "Analitik" tab: `AdminApp.tsx` `case 'analytics'` + `Sidebar.tsx` nav + `Header.tsx` PAGE_TITLES. Three tabs:
1. **Analisis Mentor** — KPI cards (tentors/ratings/avg/best), **recharts bar chart**, sortable `DataTable` (avg + 3 sub-dims), **drill-down modal** with individual ratings + **hide/restore moderation**
2. **ECOL** — KPIs (total, avg overall/content/instructor) + full submissions table with survey chips (JSON text parsed)
3. **Feedback & Complaints** — platform feedback table + **admin reply modal** (`status=REPLIED` + `adminReply`), LP feedback table (difficulty badges, recommend thumbs)

### Backend enhancements (`server/routes/feedback.routes.ts`, 302 lines)
1. Tentor aggregate now **`WHERE status='PUBLISHED'`** — hiding a bad rating actually changes displayed averages
2. Drill-down supports **`?includeHidden=1`** — **admin-only, role-gated inside the handler** (`req.user?.role === 'admin'`) so moderated ratings can be restored

### i18n
New top-level `analytics` block (~20 keys) in both admin locales; also **fixed a pre-existing double-nested `analytics.analytics` structure**.

### Phase-4 review findings (6, all fixed)
1. 🔒 **RBAC leak (security):** `includeHidden=1` initially exposed HIDDEN ratings to any authenticated learner → gated server-side on admin role (verified)
2. Restore was dead code (drill-down filtered PUBLISHED) → `includeHidden` param
3. Aggregates included HIDDEN → moderation didn't move averages → PUBLISHED-only
4. Difficulty badge assumed English enums → normalize map (EASY/MEDIUM/HARD + MUDAH/SEDANG/SULIT) with fallback
5. Fetch failures looked like empty data → error banner + retry
6. Moderation toast reused reply-failed copy → dedicated key

---

## 7. Complete File Inventory (Phases 1–4)

### New files (10)
| File | Lines |
|:---|:---|
| `server/routes/feedback.routes.ts` | 302 |
| `server/routes/support.routes.ts` | 174 |
| `src/learner/pages/support/Support.tsx` | 580 |
| `src/shared/ui/StarRating.tsx` | 71 |
| `src/learner/lib/certificateDownload.ts` | 94 |
| `src/learner/components/ecol/EcolModal.tsx` | 271 |
| `src/learner/components/ratings/TentorRatingForm.tsx` | 220 |
| `src/learner/components/ratings/LearningPathFeedbackModal.tsx` | 231 |
| `src/learner/components/ratings/PlatformFeedbackModal.tsx` | 184 |
| `src/admin/pages/Analytics.tsx` | 719 |

### Modified files
`server/db/init.ts` (4 tables + ALTERs + version) · `server/index.ts` (mount routes) · `server/middleware/authorize.ts` (RBAC rules) · `server/routes/certificates.routes.ts` (ECOL gate) · `src/admin/pages/Support.tsx` · `src/admin/pages/Settings.tsx` · `src/admin/AdminApp.tsx` · `src/admin/components/layout/Sidebar.tsx` · `src/admin/components/layout/Header.tsx` · `src/learner/LearnerApp.tsx` · `src/learner/components/layout/Sidebar.tsx` · `src/learner/components/layout/Header.tsx` · `src/learner/pages/courses/CourseDetail.tsx` · `src/learner/pages/courses/CoursePlayer.tsx` · `src/learner/pages/learningPaths/LearningPaths.tsx` · `src/learner/pages/account/Settings.tsx` · `server/db/pg/columnCase.generated.ts` (regenerated) · locales `{id,en}/{learner,admin,common}.json`

---

## 8. Database Final State (5 tables, all live)

| Table | Status |
|:---|:---|
| `support_tickets` (+ 4 columns) | ✅ Live |
| `ecol_submissions` | ✅ Live (unique learner+course) |
| `tentor_ratings` | ✅ Live |
| `learning_path_feedback` | ✅ Live |
| `platform_feedback` | ✅ Live |

All changes **additive-only** — no existing table/column/row was altered or dropped. Current row counts are clean (0 test rows; app seed data for users/courses intact).

---

## 9. API Surface Reference (all endpoints, method → access)

**Support:** `POST /api/support` (AUTH) · `GET /api/support` (AUTH) · `GET /api/support/all` (admin) · `PUT /api/support/:id` (admin) · `GET /api/support/config` (public/AUTH)
**ECOL:** `POST /api/ecol` (AUTH) · `GET /api/ecol/check/:courseId` (AUTH) · `GET /api/ecol` (admin)
**Tentor ratings:** `POST /api/tentor-ratings` (AUTH) · `GET /api/tentor-ratings/:tentorId` (public, PUBLISHED only; admin may add `?includeHidden=1`) · `GET /api/tentor-ratings` (admin, aggregate PUBLISHED-only) · `PUT /api/tentor-ratings/:id` (admin, moderation)
**LP feedback:** `POST /api/learning-path-feedback` (AUTH) · `GET /api/learning-path-feedback` (admin)
**Platform feedback:** `POST /api/feedback` (AUTH) · `GET /api/feedback` (admin) · `PUT /api/feedback/:id` (admin, reply)
**Certificates:** `GET /api/certificates/:id/render` (ECOL-gated, admin bypass) · `POST /api/certificates/generate` (admin)

---

## 10. Validation Methodology (how work was proven — replicate this)

1. **Typecheck:** `npm run lint` → expect `0` errors in changed files; the `96` total errors are the documented pre-existing `community/` folder (never touch it). Takes ~2–3 min.
2. **i18n coverage:** small temp Python script extracts every `t('ns.key')` from the TSX and validates against both locale JSONs; delete the script after.
3. **curl E2E against live API (:3005):** login via `/api/auth/login` (cookie jar), then exercise each flow — create → read → moderate → reply → RBAC checks (learner must get 403 on admin reads; unauthenticated 401).
4. **DB seed → verify → cleanup:** insert test rows with prefixed ids (e.g. `p4x%`), verify the API returns them, then `DELETE ... WHERE id LIKE 'p4x%'` and confirm row counts return to baseline. **Never leave test data.**
5. **Vite module smoke check:** `curl 'http://localhost:3000/src/admin/pages/Analytics.tsx'` — if Vite returns JS (not an error overlay), the module compiles. Plus grep the route wiring.
6. **Browser automation is UNRELIABLE here** (chrome-devtools agent flakiness seen in Phases 2–4) — rely on 1–5 instead.

### Test credentials
- **Admin:** `alex@jagoai.com` / `jagoai_dev_admin_2026`
- **Learner:** `budi.s@email.com` / `password123` (also `siti`/`password123`)

### DB access
```bash
docker exec jagoai_postgres psql -U jagoai -d jago_ai_school -c "<SQL>"
```

---

## 11. Pitfalls & Lessons (each one cost time — read before continuing)

1. **Schema-version gate trap:** new tables/columns in `init.ts` don't reach the live DB without manual psql application or a version bump.
2. **`gen:column-case` is mandatory** after schema changes — camelCase keys silently become `undefined`.
3. **i18n blocks must be top-level** in locale JSON; nested blocks render raw keys.
4. **TS 5.8 union narrowing:** use `result.ok === false` discriminant checks, not `!result.ok`.
5. **Browser-use agent is flaky** — validate via typecheck + curl E2E + i18n scripts.
6. **RBAC is URL-pattern-based and unlisted = public:** role-gate any new query-param behavior inside handlers (the `includeHidden` leak).
7. **Don't trust enum values across layers:** learner forms post English enums (`EASY/MEDIUM/HARD`); normalize defensively on display.
8. **Admin uses tab-switch routing**, not Router routes — add `case 'x'` to `AdminApp.tsx`.
9. **Tailwind v4 arbitrary values:** avoid non-existent classes like `left-6.5` (dead class).
10. **Modal hygiene:** unmount-safe `setTimeout` via `useRef` + cleanup; portal modals via `createPortal(..., document.body)` with `AnimatePresence` outside the conditional.

---

## 12. Workflow Blueprint (how each phase was executed — the "recognizable workflow")

1. **Plan first, get approval:** each phase started with an implementation-plan `.md` (scope, files, APIs, validation) reviewed by Darren before coding.
2. **Verify live state before building:** check the DB for tables/columns (schema-version gate), confirm endpoints exist with a curl, read the existing UI patterns (Sidebar/Header/DataTable/Symbol).
3. **Backend → shared → UI → wiring → i18n:** build isolated new components, make surgical edits to existing pages, then add i18n keys (top-level blocks) and run coverage.
4. **Code review loop:** `code-reviewer-deepseek-flash` reviews all changes → fix every finding (Phase 3: 7 fixes, Phase 4: 6 fixes incl. 1 security leak) → re-run validation.
5. **Validate:** typecheck (0 in changed files) → i18n coverage → curl E2E (RBAC + full flows) → seed/verify/cleanup → Vite module smoke check.
6. **Document:** handoff summaries + `progress_report_phase2_3.md` updated after each phase; temp scripts always deleted.

---

## 13. Where to Go From Here (module is complete — optional next steps)

- **Server-side pagination** on the 4 analytics GETs (`?limit/offset`) for large datasets (the breakdown's pagination requirement is currently satisfied client-side via DataTable).
- **CSV export** buttons per analytics tab.
- **Date-range / trend filters** on ECOL & feedback tabs.
- Learner-facing **tentor profile page** showing the public per-tentor ratings endpoint.
- **QA pass** on the live flows in the browser (the environment's browser agent is flaky, so a human/browser check is worthwhile before handover).

---

## 14. Fix Phase (2026-08-03) — Complain-Feature Manual-Test Issues

After the QA pass, a manual test (`Testing Complain an Feedback + Rating.txt`) found **9 issues** in the Support Hub / Ticket Desk. All were fixed and re-verified — **no schema changes**, only `app_settings` row updates.

### What was fixed

| Issue | Fix |
|:---|:---|
| WhatsApp number | `6282115190863` in DB + all fallbacks + UI; displays `+62-821-1519-0863`; `wa.me` link auto-directs to app |
| Support email | `jagoai.business@gmail.com` in DB + 3 fallbacks + UI |
| Emoji / too much color | 🎧 removed from badge; 4 channel cards unified to the brand palette (semantic colors only for status) |
| Unique ticket number | `ticketNo = JGS-<id>` returned by POST/GET/all; shown as badge in learner tickets + dedicated admin column + in notifications + success toast |
| Learner UI responsive | `w-[90%]` → fluid `max-w-4xl`; `min-w-0`/wrap/break-all on cards & badges |
| Admin priority filter | New dropdown (Semua / Urgent / Normal) next to category filter |
| Admin delete | `DELETE /api/support/:id` (admin-only RBAC) with **RESOLVED-only 400 guard**; button only visible on resolved tickets + `confirm()` danger dialog + toasts |
| Admin UI responsive | Filter row full-wrap, pills wrap, dedicated ticketNo column, modal scrolls |
| Notifications on every admin action | IN_PROGRESS / RESOLVED / reopen / reply / delete all seed owner notifications (deduped when reply+status sent together) |

### Key files touched
- `server/routes/support.routes.ts` (+ticketNo, +DELETE, +status notifications, +404 guard, fallbacks)
- `server/middleware/authorize.ts` (DELETE admin-only), `server/routes/authReset.routes.ts` (fallback)
- `src/learner/pages/support/Support.tsx`, `src/admin/pages/Support.tsx`, `src/admin/pages/Settings.tsx`
- 4 locale files (new keys, emoji removed)
- DB `app_settings` (2 rows)

### Verification
- ✅ `tsc --noEmit`: 0 errors in changed files (96 pre-existing `community/`)
- ✅ **E2E `qa_fix_e2e.sh`: 14/14 pass** (config, ticketNo, delete guard 400/200, notifications in DB, learner DELETE 403)
- ✅ i18n coverage: no missing keys (id + en, admin + learner)
- ✅ Vite smoke: 0 transform errors on all 3 modules
- ✅ Cleanup: 0 test tickets / 0 test notifications

### Docs for this phase
- `fix_implementation_plan_complain_feature.md` — full plan + §7 implementation report
- `qa_report_feedback_complain_rating.md` — Addendum with the fix-verification matrix
- `qa_fix_e2e.sh` — reusable 14-case regression script

---

*Master summary prepared by Darren's Freebuff Agent (Buffy) — end of all phases + fix phase.*
