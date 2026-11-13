# 📊 Progress Report — Phase 2, 3 & 4

**Feedback, Complain & Rating Module — JagoAI School**

| | |
|:---|:---|
| **Author** | Darren's Freebuff Agent (Buffy) |
| **Date** | 2026-08-03 |
| **Project** | JagoAI School (`D:\1. ASET JAGOAI\2. VIBE CODED\jagoaischool`) |
| **Module** | 4. Feedback, Complain & Rating |
| **Status** | Phase 1 ✅ (handoff by previous agent) · **Phase 2 ✅ · Phase 3 ✅ · Phase 4 ✅** |
| **Stack** | React 18 + TS · Vite 6 · Tailwind v4 · Express + TS · PostgreSQL 16 (Docker, port 5434) · raw SQL via `PgCompatPool` (`?` → `$1`) |

---

## 1. Executive Summary

Three full phases of the Feedback, Complain & Rating module were implemented end-to-end:

- **Phase 2 — Complain System:** A complete learner-facing **Support Hub** (tickets, WhatsApp, Email, FAQ), an upgraded **admin ticket desk** with category/channel columns and filters, a configurable WhatsApp support number, and a hardened backend (`support.routes.ts` rewritten with notifications + email + `assignedTo`/`closedAt`).
- **Phase 3 — Rating & Feedback:** A reusable **StarRating** component, the **ECOL survey** that gates certificate downloads, a **tentor rating** form with sub-dimensions, **learning-path feedback**, **platform feedback**, and a live-DB migration that brought the Phase-1 tables online.
- **Phase 4 — Admin Analytics:** A 3-tab **admin analytics dashboard** (tentor aggregates + drill-down + moderation, ECOL submissions, feedback & complaints with admin replies) consuming the ready Phase-1 admin APIs — **pure frontend + 1 small backend enhancement**.

**Bottom line:** ~2,100 lines of new code across 9 new files (Phases 2–3) + a 700+ line analytics page (Phase 4), 5 new database tables verified live, 0 TypeScript errors introduced, the certificate-gate flow proven end-to-end, and the analytics page validated with seeded-data E2E including an RBAC leak found & fixed during review.

---

## 2. Phase 2 — Complain System

### 2.1 Goal
Give learners four ways to raise complaints (Ticket, WhatsApp, Email, FAQ/Help Center) and give admins a proper ticket desk with categorization — built on top of the Phase-1 `support_tickets` extension (category/channel/assignedTo/closedAt).

### 2.2 Backend (`server/routes/support.routes.ts` — 174 lines)
| Endpoint | What changed |
|:---|:---|
| `POST /api/support` | Now validates + stores `category` (GENERAL/TECHNICAL/PAYMENT/COURSE/ACCOUNT) and `channel` (TICKET/WHATSAPP/EMAIL/ARTICLE); **notifies all admins** via the `notifications` table; **emails the support inbox** via SMTP (graceful no-op when SMTP is unconfigured) |
| `GET /api/support` | Returns the authenticated user's own tickets (unchanged) |
| `GET /api/support/all` | Admin — all tickets |
| `PUT /api/support/:id` | Supports `assignedTo`; **auto-sets `closedAt` on RESOLVED** and clears it when reopened; **notifies the ticket owner** when an admin replies |
| `GET /api/support/config` | **NEW public endpoint** — returns configured WhatsApp number + support email + category list for the learner hub (no secrets) |

- **RBAC:** explicit `AUTH` rules for `POST`/`GET /api/support` added to `server/middleware/authorize.ts` (verified: unauthenticated → 401, learner hitting `/all` → 403).

### 2.3 Admin UI
- **`src/admin/pages/Support.tsx`** (437 lines) — added **Category & Channel columns** with colored badges, a **category filter dropdown**, `assignedTo`/`closedAt` display, and category/channel context inside the reply modal.
- **`src/admin/pages/Settings.tsx`** (158 lines) — new **"Nomor WhatsApp Dukungan"** field (saved to `app_settings`, used by `GET /api/support/config`).

### 2.4 Learner UI — Support Hub (`src/learner/pages/support/Support.tsx` — 580 lines)
A complete bilingual help center:
- Hero banner ("Pusat Bantuan & Keluhan")
- **4 channel cards**: Tiket Dukungan, WhatsApp (`wa.me` deep link), Email (`mailto:`), Tiket Saya
- **Ticket form** with category picker (5 categories) + priority selector
- **My Tickets** tracker with status badges (Terbuka/Diproses/Selesai), admin reply display, and resolved timestamps
- **FAQ accordion** (5 questions) to deflect common complaints (certificate, payment, refund, video playback, password)
- Wired into `LearnerApp.tsx`, `Sidebar.tsx` ("Pusat Bantuan" + LifeBuoy icon), `Header.tsx`

### 2.5 Phase-2 Bug Found & Fixed
During review, the learner `support` i18n block had landed **inside `auth`** instead of top-level — the page would have rendered raw keys like `learner:support.title`. Fixed by moving it to top-level in both `id`/`en` `learner.json` (71 keys each).

### 2.6 Phase-2 Validation
- ✅ `npm run lint`: **0 errors in changed files** (96 pre-existing errors are the documented `community/` folder — untouched)
- ✅ JSON validity for all 6 touched locale files
- ✅ Full API round-trip: ticket create (category stored) → list → admin reply + resolve (`closedAt` set) → owner notification
- ✅ RBAC: 401/403 enforced correctly
- ✅ i18n key coverage: all 60 learner keys + 41 admin `support.*` keys + `nav.support` resolve in both languages
- ✅ Browser render: Support page loads with no console errors

---

## 3. Phase 3 — Rating & Feedback

### 3.1 Goal
User-facing rating and feedback mechanisms, including the critical **ECOL gateway** — a learner must submit the End-of-Course/Learning survey before they can download their certificate.

### 3.2 ⚠️ Critical Discovery (fixed first)
The 4 Phase-1 tables (`ecol_submissions`, `tentor_ratings`, `learning_path_feedback`, `platform_feedback`) **did not exist in the live DB** — `initDb()` records `__schema_version__ = 4` and skips the entire DDL replay on boot (same root cause as Phase 2's missing columns). Any POST to those endpoints would have 500'd.

**Fix (additive-only, zero impact on existing data):**
- Applied the exact `CREATE TABLE IF NOT EXISTS` statements from `init.ts` via `docker exec psql`
- Added the guarded `uq_ecol_learner_course` unique constraint (DO block, idempotent)
- Re-ran `npm run gen:column-case` (211 entries) so new columns return camelCase keys
- Verified pre-existing tables untouched (users/courses/tickets row counts unchanged)

### 3.3 New Shared Component
**`src/shared/ui/StarRating.tsx`** (71 lines) — reusable controlled 5-star input:
- Interactive mode: hover preview, click to set, keyboard-accessible (`radiogroup`/`radio` roles)
- `readOnly` mode for static displays
- Uses the existing `Symbol` Material icon; matches the app's design language
- Now used by all 4 feedback forms (previously star UIs were duplicated inline)

### 3.4 ECOL + Certificate Unlock (core of Phase 3)
| Piece | File | What it does |
|:---|:---|:---|
| Certificate download helper | `src/learner/lib/certificateDownload.ts` (94 lines) | Fetches server-rendered HTML → iframe → html2canvas → jsPDF (same proven pattern as the Events certificate download); **surfaces `ECOL_REQUIRED` distinctly**; `try/finally` guarantees iframe cleanup |
| ECOL survey modal | `src/learner/components/ecol/EcolModal.tsx` (271 lines) | Star ratings (overall/content/instructor/platform) + feedback + suggestions + survey checkboxes; POSTs to `/api/ecol`; handles 409 duplicate state; auto re-triggers download on success |
| Cert card (CourseDetail) | `src/learner/pages/courses/CourseDetail.tsx` (771 lines) | When course is 100% complete, shows a **"Sertifikat Kursus"** card → looks up the learner's cert (`GET /api/users/:id/certificates`) → download button → on `ECOL_REQUIRED` opens the ECOL modal |

**The flow (verified end-to-end):**
```
Course 100% complete → Cert card → Download → 403 { code: 'ECOL_REQUIRED' }
  → ECOL modal opens → learner submits survey (POST /api/ecol)
  → auto re-download → 200 HTML → PDF saved 🎉
```

### 3.5 Tentor Rating
- **`src/learner/components/ratings/TentorRatingForm.tsx`** (220 lines) — overall rating + 3 sub-dimensions (teaching skill, communication, helpfulness) + optional review; POSTs to `/api/tentor-ratings`; handles 409 "already rated".
- **Entry points:**
  1. CourseDetail mentor card — "Nilai Tentor" button (shown when the course has a real `mentorId`)
  2. CoursePlayer **course-completion prompt modal** — after the final module, offers "Isi ECOL" + "Nilai Tentor" (838-line CoursePlayer modified)

### 3.6 Learning Path Feedback
- **`LearningPathFeedbackModal.tsx`** (231 lines) — star rating + difficulty (Mudah/Sedang/Sulit) + "recommend to a friend?" toggle + textarea; POSTs to `/api/learning-path-feedback`; handles 409.
- Wired into `LearningPaths.tsx` (270 lines) — "Beri Feedback" button for enrolled paths.

### 3.7 Platform Feedback
- **`PlatformFeedbackModal.tsx`** (184 lines) — category chips + star rating + required text; POSTs to `/api/feedback`.
- Wired into learner **Settings** (375 lines) — new "Feedback & Dukungan" section.

### 3.8 i18n
- New **top-level** blocks in `src/locales/{id,en}/learner.json`: `ecol`, `tentorRating`, `learningPathFeedback`, `platformFeedback` + additions to `courseDetail`, `coursePlayer`, `settings`, `learningPaths`
- Applied the Phase-2 lesson: blocks must be top-level (the script-based injection validated this)
- **All 115 keys verified present in both languages** via a coverage script

### 3.9 Phase-3 Code Review Findings (all fixed)
1. 🔧 **iframe DOM leak** in `certificateDownload.ts` on error paths → wrapped in `try/finally`
2. 🔧 Unused `StarRating` import in `CourseDetail.tsx` → removed
3. 🔧 ECOL modal lacked a dedicated **409 duplicate state** (inconsistent with sibling modals) → added `alreadySubmitted` banner + i18n key
4. 🔧 Dead `left-6.5` Tailwind class in LP toggle → removed
5. 🔧 `setTimeout` after unmount in all 4 modals → unmount-safe via `useRef` + cleanup effect
6. 🔧 Post-ECOL auto-download failures were swallowed → now surfaced on the cert card
7. 🔧 TS union narrowing on `CertDownloadResult` → canonical `result.ok === false` discriminant check

### 3.10 Phase-3 Validation
- ✅ `npm run lint`: **0 errors in all 15+ new/modified files** (96 total are pre-existing `community/` issues)
- ✅ JSON validity: both locale files parse
- ✅ i18n coverage: 115/115 keys in id + en
- ✅ **E2E gate flow** (curl, verified twice): render → `ECOL_REQUIRED` → submit ECOL → render `200`
- ✅ Tentor rating / LP feedback / platform feedback POSTs all return `201 success`
- ✅ All test data cleaned from DB; temp scripts removed

---

## 4. Phase 4 — Admin Analytics

### 4.1 Goal
The module's last layer: give admins **read + moderate** dashboards over everything learners submitted in Phase 3 — tentor rating aggregates, ECOL survey submissions, and feedback/complaint feeds. The Phase-1 backend already exposed all the admin-only read APIs, so this phase was mostly **admin frontend**.

### 4.2 The Page — `src/admin/pages/Analytics.tsx` (720 lines)
Wired into the admin shell as a new "Analitik" tab (`AdminApp.tsx` route `case 'analytics'`, `Sidebar.tsx` nav item, `Header.tsx` page title). Three tabs:

**Tab 1 — Analisis Mentor (Tentor):**
- KPI cards: total tentors, total ratings, overall average, best tentor
- **recharts bar chart** (avg rating per tentor)
- Sortable `DataTable`: tentor, total ratings, stars + sub-dimension averages (teaching/communication/helpfulness)
- **Drill-down modal** per tentor: individual ratings (learner, course, stars, review, date) with **moderation** — hide/restore (status badge toggles)

**Tab 2 — ECOL Submissions:**
- KPIs: total submissions, avg overall/content/instructor
- Full table: learner, course/path, 4 sub-scores, feedback, survey chips (parsed from JSON text)

**Tab 3 — Feedback & Complaints:**
- Platform feedback table with **admin reply modal** (sets `status=REPLIED` + `adminReply`), status badges
- Learning-path feedback table: difficulty badges (Mudah/Sedang/Sulit), would-recommend thumbs, feedback text

### 4.3 Backend Enhancements (`server/routes/feedback.routes.ts`)
The analytics APIs existed but needed two small fixes to make moderation meaningful:
1. **Aggregate now counts PUBLISHED ratings only** (`WHERE tr.status = 'PUBLISHED'`) — hiding a bad rating now actually changes the dashboard averages.
2. **Drill-down supports `?includeHidden=1`** (admin-only, role-gated in the handler) so hidden ratings can be reviewed and **restored** — previously hidden ratings vanished forever.

### 4.4 i18n
New **top-level `analytics` block** in `src/locales/{id,en}/admin.json` — 20 keys (tabs, KPIs, table headers, modal, empty states, difficulty, moderation, error/retry). Also **fixed a pre-existing double-nested `analytics.analytics` structure** left over from an earlier phase.

### 4.5 Phase-4 Code Review Findings (all fixed)
1. 🔧 **RBAC leak (security):** `?includeHidden=1` exposed HIDDEN ratings to any authenticated learner → now gated on `req.user.role === 'admin'` server-side (verified: learner gets PUBLISHED-only, admin gets all)
2. 🔧 **Restore was dead code:** drill-down filtered `status='PUBLISHED'` so hidden ratings could never reappear → added the admin-only `includeHidden` param
3. 🔧 **Aggregates included HIDDEN ratings** → moderation didn't change displayed averages → aggregate now PUBLISHED-only
4. 🔧 **Difficulty badge** assumed English enums → added normalize map (EASY/MEDIUM/HARD + MUDAH/SEDANG/SULIT) with raw-value fallback
5. 🔧 **Fetch failures looked like empty data** → error banner with retry button
6. 🔧 Moderation failure toast reused the reply-failed copy → dedicated `moderationFailed` key

### 4.6 Phase-4 Validation
- ✅ `npm run lint`: **0 errors in all changed files** (96 total remain the pre-existing `community/` issues)
- ✅ i18n: 52 static keys + dynamic `difficulty.{easy,medium,hard}` verified in both locales
- ✅ **E2E (curl, seeded then cleaned):** drill-down (2 PUBLISHED) → moderate hide → count drops → restore → reply to platform feedback persists (`REPLIED` + reply text) → ECOL surveyData parses → learner 403 on all admin reads
- ✅ **RBAC re-verified after fix:** admin `includeHidden=1` → HIDDEN visible; learner `includeHidden=1` → PUBLISHED only
- ✅ Vite module smoke check: `Analytics.tsx` transforms with 0 errors; route + header title wired
- ✅ All seeded analytics data cleaned; tables back to 0 rows (Phase-3 baseline)

---

## 5. Database — Final State

| Table | Purpose | Status |
|:---|:---|:---|
| `support_tickets` (+ 4 Phase-1 columns) | Complaint tickets | ✅ Live |
| `ecol_submissions` | ECOL survey (gates cert download) | ✅ Live (unique learner+course) |
| `tentor_ratings` | Tentor ratings with sub-dimensions | ✅ Live |
| `learning_path_feedback` | LP feedback | ✅ Live |
| `platform_feedback` | General platform feedback | ✅ Live |

All created additively — **no existing table, column, or row was altered or dropped**.

---

## 6. Files Changed — Summary

### New files (10)
| File | Lines |
|:---|:---|
| `server/routes/support.routes.ts` | 174 |
| `src/learner/pages/support/Support.tsx` | 580 |
| `src/shared/ui/StarRating.tsx` | 71 |
| `src/learner/lib/certificateDownload.ts` | 94 |
| `src/learner/components/ecol/EcolModal.tsx` | 271 |
| `src/learner/components/ratings/TentorRatingForm.tsx` | 220 |
| `src/learner/components/ratings/LearningPathFeedbackModal.tsx` | 231 |
| `src/learner/components/ratings/PlatformFeedbackModal.tsx` | 184 |
| `src/admin/pages/Analytics.tsx` *(Phase 4)* | 720 |

### Modified files (8 + locales)
| File | What changed |
|:---|:---|
| `server/middleware/authorize.ts` | AUTH rules for support + feedback endpoints |
| `src/admin/pages/Support.tsx` | Category/Channel columns + filter |
| `src/admin/pages/Settings.tsx` | WhatsApp support config field |
| `src/learner/pages/courses/CourseDetail.tsx` | Cert card + tentor rating + ECOL modal |
| `src/learner/pages/courses/CoursePlayer.tsx` | Course-completion prompt (ECOL + tentor) |
| `src/learner/pages/learningPaths/LearningPaths.tsx` | LP feedback button |
| `src/learner/pages/account/Settings.tsx` | Platform feedback section |
| `src/learner/LearnerApp.tsx` + `Sidebar.tsx` + `Header.tsx` | Support tab wiring |
| `src/locales/{id,en}/learner.json`, `admin.json`, `common.json` | New i18n blocks |
| `src/admin/AdminApp.tsx` + `Sidebar.tsx` + `Header.tsx` *(Phase 4)* | Analytics tab wiring |
| `server/routes/feedback.routes.ts` *(Phase 4)* | PUBLISHED-only aggregate + admin-gated `?includeHidden=1` |

*(Phase-1 files — `db/init.ts`, `certificates.routes.ts` ECOL gate — were already in place and remain unchanged in Phases 2–4.)*

---

## 7. Key Lessons / Risks for Future Work

1. **Schema-version gate trap:** `initDb()` skips DDL replay when `__schema_version__` matches — new tables/columns added to `init.ts` **never reach the running DB** unless applied manually or the version is bumped. Always re-verify live tables before wiring UI to them.
2. **`gen:column-case` is mandatory** after new tables/columns — otherwise camelCase keys silently return `undefined`.
3. **i18n blocks must be top-level** in `learner.json` — a nested block renders raw keys.
4. **TS union narrowing:** use `result.ok === false` (discriminant literal check), not `!result.ok`, on discriminated unions in this codebase's TS 5.8 setup.
5. **Browser automation (browser-use) is flaky** in this environment — rely on typecheck + curl E2E + i18n coverage scripts for validation.
6. **RBAC is URL-pattern based:** the per-tentor drill-down was deliberately public (unlisted) — any new query-param features on public endpoints must be **role-gated inside the handler** (the `includeHidden` leak).
7. **Don't trust enum values blindly across layers:** learner forms post English enums (`EASY/MEDIUM/HARD`) — defensive normalization on the admin side prevented badge breakage.

---

## 8. How to Verify Locally

```bash
cd "D:/1. ASET JAGOAI/2. VIBE CODED/jagoaischool"
npm run dev            # Vite :3000 + Express :3005
# Learner:  budi.s@email.com / password123  → "Pusat Bantuan" & "Settings → Feedback"
# Admin:    alex@jagoai.com / jagoai_dev_admin_2026 → "Tiket Dukungan"
```

**Admin analytics quick test (API):**
```bash
# Admin: tentor aggregate (PUBLISHED only) + drill-down incl. hidden + reply to feedback
curl -b cj http://localhost:3005/api/tentor-ratings
curl -b cj 'http://localhost:3005/api/tentor-ratings/5?includeHidden=1'
curl -b cj -X PUT -H 'Content-Type: application/json' \
  -d '{"status":"REPLIED","adminReply":"Terima kasih!"}' \
  http://localhost:3005/api/feedback/<id>
# Learner must get 403 on all of the above
```

**ECOL gate quick test (API):**
```bash
# 1. Admin issues a cert for a course the learner hasn't rated
curl -b cj -H 'Content-Type: application/json' \
  -d '{"userId":"1","courseId":"3","courseTitle":"Test"}' \
  http://localhost:3005/api/certificates/generate
# 2. Learner tries to render → expect {"code":"ECOL_REQUIRED"}
curl -b cj http://localhost:3005/api/certificates/<ID>/render
# 3. Submit ECOL → then render again → 200
curl -b cj -H 'Content-Type: application/json' \
  -d '{"courseId":"3","overallRating":5}' http://localhost:3005/api/ecol
```

---

*Report prepared by Darren's Freebuff Agent — end of Phase 2–4 summary.*
