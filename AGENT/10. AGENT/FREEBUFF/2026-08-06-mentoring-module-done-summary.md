# Mentoring Module — DONE ✅ (2026-08-06)

**Repo:** `D:\1. ASET JAGOAI\2. VIBE CODED\jagoaischool` · branch `afdikk` · remote `github.com/afdikk/JagoAISchool`
**Commit:** `8d2f12e feat: mentoring module done` (pushed to origin/afdikk; rebased on top of remote `c90388a` — discussion/certification/seminar merges)

---

## What was built — full module scope

### 🧑‍🎓 Learner side
- **Mentoring catalog** (`src/learner/pages/mentoring/Mentoring.tsx`) — mentor cards, search, expertise tags, price filter, pagination, pay flow for approved sessions
- **Mentor detail + booking** (`MentorDetail.tsx`) — profile, ratings, fee, weekly calendar (`LearnerMentorCalendar.tsx`), date window (today → +14 days), preset slots, time picker, topic list + **"Other (tulis sendiri)"** custom topic, blocked-time guard, pay-after-approval (QR payment after mentor approves)
- Old `Consultation.tsx` orphaned; removed old "Consultation Service" nav item (Header/Sidebar)

### 🧑‍🏫 Tentor side
- **Calendar tab** (`MentorCalendar.tsx`) — 2-week window (weekOffset 0–1), click empty slot to block, click red slot to edit/delete, inline block editor (time + reason), conflict warning when learners already booked
- **Consultation schedule** (`ConsultationSchedule.tsx`) — sessions list, avg rating, complete/decline flow, opens **SessionDetailPage** (new)
- **Set availability** (`SetAvailabilityModal.tsx`) — bulk slot creation
- **Dashboard** metrics + **consultation cards** with real student ratings

### ⚙️ Backend (`server/routes/mentoring.routes.ts` + others)
- Slot CRUD, blocked-days CRUD, calendar endpoint (blocked + booked dates per month)
- Booking lifecycle: SCHEDULED → APPROVED → COMPLETED, decline + reason, cancel + **80% refund**, auto-expire after 3 days, **slot-conflict guard (409)**, **blocked-time guard (409 BLOCKED_TIME)**
- **Pay-after-approval (Phase A)**: `PUT /:id/pay`, `isPaid`/`paidAt`, double-pay → 409
- **Blocked-day window (Phase B)**: learner booking window +14d, tentor calendar 2-week clamp
- RBAC scoping (tentor only owns own data), notifications for all transitions
- **Learner rating**: `PUT /api/consultations/:id/rating` (only write path for ratings)

---

## Bugs fixed today (all verified live)
| # | Bug | Fix |
|---|-----|-----|
| H1 | Double-rating overwrote the first rating (200) | Column-case map lost `studentrating` (generator didn't know `JSONB`) → regenerated 257-entry map; second rating now **409**; tentor UI shows real ratings |
| H2 | `events.mentorname` → admin transactions 500 | `e.mentorName` → `e.mentor_name` (real column) |
| H3 | Fake 5★ rating hole | `community.routes.ts` + `mentoring.routes.ts` no longer write `studentRating` on COMPLETE — learner-only via rating endpoint |
| H4 | Learner calendar crash (`undefined.match`) | `/slots` returns raw lowercase keys (`slotstart`) → normalize on fetch + null-safe parsers |
| H5 | Tentor blocked day saved on WRONG date | `toISOString()` (UTC) shifted local-midnight dates −1 day in WIB → local components (`getFullYear/getMonth/getDate`) |
| H6 | Learner booking/booked-check off-by-one | Same UTC shift → `localDateStr()` used everywhere (booking date, booked check, month param); month-boundary fetches |
| H7 | MentorDetail preset slots `undefined - undefined` | `normalizeSlot()` handles lowercase/null slot keys |

---

## QA
- `mentoring_qa_e2e.sh` → **54 PASS / 0 FAIL**
- `mentoring_qa_flow5.sh` → **5 PASS / 0 FAIL**
- **Total 59/59** vs handoff target 34+/≤2 → **production-ready for tested scope**
- Suites are idempotent; DB restored to baseline after runs (0 QA rows)

## Memory files (this folder)
- `2026-08-06-mentoring-module-done-summary.md` (this)
- `mentoring_qa_report_2026-08-06-green.md` — full 59/59 report + script fixes
- `mentoring_test_cases_2026-08-06.md` — 19 API + 13 UI test cases for other agents
- `2026-08-06-mentoring-fixes-complete.md` — backend fixes + hotfixes (calendar crash, date shift)
- `2026-08-06-mentoring-state-check.md` — pre-work state audit

## Post-merge deep check (app crash triage) ✅
**Symptom:** App wouldn't open — Vite 500 on `src/discussion/DiscussionApp.tsx` + `Failed to fetch dynamically imported module: LearnerApp.tsx`.

**Root cause:** NOT the merge itself. The Vite dev server tried to serve those modules **during** `npm install` — `react-markdown` / `react-syntax-highlighter` (discussion module's new deps) didn't exist yet → transform 500 → LearnerApp dynamic import failed. Browser cached the failure.

**Verified clean (all evidence):**
- `npm run build` (prod) → exit 0, all chunks bundle (LearnerApp, TentorApp, DiscussionApp, AdminApp)
- `npx tsc --noEmit` → 0 errors
- Vite transforms: `DiscussionApp.tsx` + `LearnerApp.tsx` → **200** (deps now optimized, 18 entries)
- API server restarted with merged code: boot log clean — DB init OK (SCHEMA_VERSION 24, forum_settings seeded, seminar seed 4 courses/12 modules/60 quiz), forum cron started
- Discussion endpoints live: `/api/discussion`·`/meta`·`/tags` → 200; mentoring `/api/mentors/:id/slots` → 200
- Git: `afdikk` in sync with origin, clean tree, dist untracked

**User action needed:** hard-refresh the browser (**Ctrl+Shift+R**) to clear the cached failed module.

## Notes
- Scratch scripts (`scripts/_*.ts`, `_*.mjs`, `probe_db.ts`, `live_phaseb.ts`, `server_*.err`, `server_pid.txt`) were **not** committed — they are one-off debug/verification artifacts. QA suites live outside the repo in this folder.
- Working tree was committed & pushed on `afdikk` (rebased onto the team's latest remote, 3 conflicts resolved additively). Next sessions can branch off clean.
