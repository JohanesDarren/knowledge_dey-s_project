# State Check — Mentoring Module (2026-08-06, pre-work session)

Repo: `D:\1. ASET JAGOAI\2. VIBE CODED\jagoaischool` · branch `afdikk`
Last commit `4d27dee "feat: added new mentoring tab"` + **large uncommitted working tree**
(+1284/-256 across server routes, learner+tentor UI, init.ts, columnCase map).
`npx tsc --noEmit` → **0 errors**. DB: `jagoai_postgres` :5434 up, schema probed live.

## What the working tree already fixes (vs 2026-08-05 QA report)
- C1 cancel `COLLATE ""` → gone. C2 refund INSERT → real transaction columns. C3 pending-mentors →
  `cvurl`+`registerdate` exist in DB. C4 reject → `rejectreason` column exists, code writes it.
  C5 duplicate `UserCheck` → single import (tsc clean).
- H2 slot-conflict (incl. COMPLETED) in booking + `isSlotTaken` helper. H3 auto-expire → lowercase
  `createdat`/`sessiondate` in both community.routes.ts + mentoring.routes.ts.
- H4 fake 5★ → `ConsultationSchedule.tsx` `handleComplete` no longer sends `studentRating`.
- M2/M5 IDOR guards on consultations+transactions. M3 DECLINED/CANCELLED badges mapped. M4 decline
  reason modal added. M6/M7 tentor scoping + ownership guards on status/meeting-link.
  M8 decline default reason "Ditolak oleh tentor".
- Phase A: booking no longer creates transaction; new `PUT /api/consultations/:id/pay`
  (pay-after-approval) + `consultations.isPaid/paidAt` (SCHEMA_VERSION 22 in init.ts).
- New: blocked-days CRUD (mentor_blocked_days snake_case cols match queries), `/api/mentors/:id/calendar`,
  tentor MentorCalendar overhaul, SetAvailabilityModal, SessionDetailPage, LearnerMentorCalendar (new).

## STILL BROKEN (verified vs live DB) — candidates for today
1. **H1 double-rating guard never fires.** `server/db/pg/columnCase.generated.ts` LACKS
   `studentrating: 'studentRating'` (it was REMOVED in the working tree; `cvurl` too).
   DB has both columns. → rating handler reads `rows[0].studentRating` = undefined →
   no 409 on second rating (overwrite allowed), and tentor UI shows 0 ratings (key `studentrating`).
   Fix: regenerate map (`npm run gen:column-case`) or add entries; guard may also read
   `studentrating ?? studentRating`.
2. **`events.mentorname` 500 (pre-existing, still live).** `GET /api/users/:userId/transactions`
   selects `e.mentorName as eventMentorName`, but `events` real column is **`mentor_name`**
   (no `mentorname`, no `eventmentorname`). Admin reading transactions → 500. Fix: `e.mentor_name`.
3. **COMPLETE endpoint still writes `studentRating`** if a client sends it
   (`mentoring.routes.ts` status handler) — latent fake-rating path; UI is fixed.
4. Cosmetics: `cvurl` unmapped → admin pending-mentors UI won't show CV link (no 500, column exists).

## Verified working pieces (do NOT re-break)
Slot conflict 409, date window, blocked-day overlap, pay-after-approval, M2 401/403/200,
rating on COMPLETED only (409 otherwise), notifications, earnings, decline-with-reason.

## Notes
- Scratch scripts untracked: scripts/_dbg.ts, _dbg2.ts, _repro.ts, live_phaseb.ts, probe_db.ts,
  _check_cols.ts (mine, 2026-08-06). server_pid.txt + server_restart*.err logs present.
- Rate limit 10/15min on POST /api/consultations — restart server to reset in-memory bucket.
