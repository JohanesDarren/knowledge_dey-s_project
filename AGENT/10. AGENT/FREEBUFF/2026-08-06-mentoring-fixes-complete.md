# 🔥 Hotfix 2 (same day): Tentor blocked-day saved on the WRONG date

**Symptom:** Tentor clicked a day on the calendar to block it — but the blocked day saved/shown was a different day.

**Root cause (proven with node sim on WIB):** `openCreateBlock` used `date.toISOString().slice(0, 10)`. Calendar cells are built at **local midnight**; in UTC+7 (WIB) that's the previous day 17:00 UTC → saved the **day before** the clicked day. Sim proof: click Aug 12 → old code saved `2026-08-11`.

**Fix (same UTC-shift class across 3 files):**
1. `src/tentor/components/calendar/MentorCalendar.tsx` — `openCreateBlock` builds YYYY-MM-DD from **local components** (`getFullYear/getMonth/getDate` + `pad`); removed dead `dateStr` in cell render.
2. `src/learner/pages/mentoring/LearnerMentorCalendar.tsx` — added `pad2`+`localDateStr`; booking date (`handleSlotClick`), booked-day check (`isHourBooked`), and `month` fetch param now local. **Bonus:** this also fixes a latent bug where the learner booked the PREVIOUS day. Month-boundary: now fetches every month the visible week spans.
3. `src/learner/pages/mentoring/MentorDetail.tsx` — `normalizeSlot()` handles raw lowercase `slotstart`/`slotend` keys (was rendering `undefined - undefined` preset slots / crash class from earlier); `parseHour`/`parseMinute` null-safe; blocked days fetched for all months in the +14d booking window.

**Server verified TZ-stable:** POST stores blockDate string as-is; GET returns `block_date::text`; calendar `monthStart/monthEnd` built from `'YYYY-MM-01'::date` casts (no UTC); conflict check = string equality on `sessionDate`. No server change needed.

**Validated:** tsc 0 errors · `scripts/_verify_date_fix.mjs` proves old=2026-08-11 vs new=2026-08-12 · code review passed (month-boundary + type-guard nits fixed). Untouched (cosmetic): admin CSV export filename still uses UTC date.

---

# 🔥 Hotfix (later same day): LearnerMentorCalendar crash

**Symptom:** Mentor detail page (learner side) crashed — `Cannot read properties of undefined (reading 'match')` at `parseHour` (LearnerMentorCalendar.tsx:36).

**Root cause (proven live):** `GET /api/mentors/:id/slots` returns **raw DB rows with lowercase keys** (`slotstart`, `slotend`) — the column-case restore isn't applied on this path. Component read `s.slotStart` → `undefined` → `undefined.match()` crash.

**Fix** (`src/learner/pages/mentoring/LearnerMentorCalendar.tsx`):
1. Fetch-time normalization: `slotStart: s.slotStart ?? s.slotstart ?? ''` (+ slotEnd, dayofweek fallback), then filter out rows missing times.
2. `parseHour`/`parseMinute` now null-safe (`t?.match`).
3. `isHourBlocked` guards missing `blockEnd` (defaults `startH + 1`).

**Verified:** tsc 0 errors · simulation `scripts/_verify_calendar_fix.mjs` reproduces exact old crash + proves new logic renders `09:00 - 10:00` (dayOfWeek 1 → Monday slot found) · code review passed. Note: `/api/mentors/:id/calendar` endpoint WAS already normalized (blockStart/blockEnd camelCase) — only the slots endpoint was raw.

---

# Mentoring Module — All QA Points Resolved (2026-08-06)

Repo: `D:\1. ASET JAGOAI\2. VIBE CODED\jagoaischool` · branch `afdikk` (uncommitted working tree)
Server: `npx tsx server/index.ts` :3005 · Postgres :5434 · **tsc --noEmit = 0 errors**

## New fixes applied today (root cause, minimal diff)
1. **columnCase map drift** — `scripts/gen-column-case.ts` SQL_TYPES had no `JSONB`; `init.ts` wrote `cvurl` lowercase.
   → added JSONB + `cvUrl` DDL casing, regenerated map (257 entries). Restores `studentrating→studentRating`
   and `cvurl→cvUrl`. Fixes: H1 double-rating guard + tentor UI showing 0 ratings + admin CV link display.
2. **`events.mentorname` 500 (the last M2/PhaseA/PhaseB failure)** — `learnerProfile.routes.ts` selected
   `e.mentorName`; real column is `e.mentor_name`. → admin `GET /api/users/:id/transactions` now 200.
3. **Fake 5★ rating hole** — BOTH status handlers (`mentoring.routes.ts` `/api/consultations/:id/status` AND
   `community.routes.ts` `/api/tentor/consultations/:id/status` — the one the tentor UI actually calls) wrote
   `studentRating` from the COMPLETE body. Removed in both; rating only via learner `PUT /:id/rating`.
4. **Learner topic "Other"** (manual test L6) — `MentorDetail.tsx` topic select + free-text input; resolved on submit.
5. **Tentor calendar 2-week window** (T3) — `MentorCalendar.tsx` week nav clamped to weekOffset 0..1 (current+next week).
6. **"Atur ketersediaan slot" → calendar tab** (T1) — new `onOpenCalendar` prop wired from `TentorApp.tsx`;
   falls back to the availability modal if prop absent.

## Live verification — `scripts/_verify_fixes.ts` → 9/9 PASS
H1 first rating 200 / second 409 / stored stays 5★ · admin transactions 200 + array · COMPLETE with fake
rating body → 200 but `studentrating` stays NULL · logins OK. Self-cleaning (deletes its own rows/users).

## Already-verified working pieces (do NOT re-break)
Slot conflict 409 (incl. COMPLETED), booking window today→+14d, blocked-day overlap 409 BLOCKED_TIME,
pay-after-approval (`PUT /:id/pay`), M2 401/403/200, tentor scoping (M6/M7), decline reason modal + default,
auto-expire (lowercase cols), notifications, earnings.

## Full QA re-verification (same day) — GREEN
`mentoring_qa_e2e.sh` → **54 PASS / 0 FAIL** · `mentoring_qa_flow5.sh` → **5 PASS / 0 FAIL** (was 31/23 + 401s before).
All flows verified: book→approve→complete→rate, double-book 409, double-rating 409, decline + reason,
cancel + 80% refund (120000) + notifications, RBAC 401/403, pending-mentors + approve/reject,
auto-expire, earnings, 10/10 notification flows.

### QA script fixes made (artifacts only, product code untouched)
- `mentoring_qa_e2e.sh`: fixed `$`-escaped bcrypt HASH (login 401s); hardcoded booking dates 08-20..24 →
  dynamic `$D2..$D6` (today+2..6, inside Phase-B +14d window); added pre-cleanup (QA E2E rows, qa users,
  ALL rate_limits, refund_% trx, QA notifications, QA blocked days for Mentor Andi/John Doe);
  `SELECT amount` → `SELECT grossamount` (real transactions column); psql `-t` space-padded `CANCELLED | LEARNER`
  grep fix; reset applicant status before no-cvUrl re-register (register now 409s on PENDING_MENTOR).
- `mentoring_qa_flow5.sh`: same status-reset + full rate_limits cleanup.
- **Gotcha discovered:** LOGIN endpoint is DB-backed rate-limited too — repeated test logins hit 429 and the
  cookie jars come back empty (tentor/admin 401s while learner still worked). Clear `rate_limits` table to fix.
- Blocked-day collision was REAL product behavior: Mentor Andi had a QA-created block 2026-08-10 09:00-12:00
  → booking 409 BLOCKED_TIME (Phase B EC16 working). Pre-cleanup removes QA blocks on test mentors only.

## Notes
- Server restart was required to pick up code changes (module cache) — restart after any server-route edit.
- Boot warning `[PG CASE] 8 kolom tidak ada di peta case: communication, overallrating, platformexperience,
  instructorrating, teachingskill, contentquality, prerequisites, wouldrecommend` — from another feature's
  tables (mentor/instructor feedback), NOT mentoring scope. Regenerate map if that feature gets worked on.
- Scratch scripts: `_verify_fixes.ts` (keep — rerunnable), `_check_cols.ts`, existing `_dbg*.ts`, `live_phaseb.ts`.
- Server PID changes on restart; `server_pid.txt` was stale/empty — netstat PID is authoritative.
