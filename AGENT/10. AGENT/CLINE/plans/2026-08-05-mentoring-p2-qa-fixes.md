# Mentoring Module — P2 QA Fixes (Security + UX)

> **Agent:** Cline | **Date:** 2026-08-05 | **Project:** `D:\1. ASET JAGOAI\2. VIBE CODED\jagoaischool` | **Branch:** `afdikk`
> **Status:** ✅ Implemented + verified live. **NOT committed** (pending user permission).
> **Predecessor:** `2026-08-05-mentoring-module-status.md` (Hermes — calendar/blocking, all done).
> **QA source:** `D:\1. ASET JAGOAI\10. AGENT\FREEBUFF\mentoring_qa_report.md` + `mentoring_qa_handoff_hermes.md`

## Context
Hermes's status report declared the calendar/blocking work (Phases 1–5) ALL DONE, and the P0/P1 QA bugs
were confirmed fixed in commit `55f2b3a`. Verified live against the DB + code: C1–C5, H1–H4 all resolved.
The remaining outstanding items were the **P2 medium bugs** (security IDOR/BOLA + UX). This plan fixed them.

## Fixed (verified live)

| Bug | Fix | Files | Live proof |
|-----|-----|-------|-----------|
| **M2** IDOR — anyone reads anyone's consultations/transactions | Added ownership guard (`userId === req.user.id` unless admin) + 401 if not auth | `learnerProfile.routes.ts` (GET consultations + transactions) | learner→own=200(10 rows); learner→admin's=**403** ✅ |
| **M3** Tentor BOLA — GET returned ALL consultations (scoping was a client `?tentorName=` param) | Force-scope by `req.user.name` (admin may view all / filter) | `community.routes.ts` GET `/api/tentor/consultations` | tentor sees only own (17 rows, 1 distinct tentor) ✅ |
| **M6** Tentor BOLA — `PUT /api/consultations/:id/status` no ownership check | Added ownership guard (mentor match or admin) before transition | `mentoring.routes.ts` status handler | cross-tentor APPROVE → **403** ✅ |
| **M7** Tentor BOLA — `PUT /api/tentor/consultations/:id/meeting-link` no ownership check | Fetch row + ownership guard before update | `mentoring.routes.ts` meeting-link handler | cross-tentor meeting-link edit → **403** ✅ |
| **M5** Decline reason never persisted (frontend path used community handler w/o reason support) | Added `reason` destructuring + persist `cancelReason` on DECLINED (default "Ditolak oleh tentor") + reason in notification | `community.routes.ts` status handler | decline w/ reason → saved; w/o reason → default ✅ |
| **M4** Decline used `window.confirm`, sent no reason | Replaced with a reason-input modal (design.md §7 compliant); sends `{status:'DECLINED', reason}` | `ConsultationSchedule.tsx` + i18n (en/id) keys | tsc clean; modal wired ✅ |
| **M1** DECLINED/CANCELLED mis-rendered as COMPLETED | Widened `StudentConsultation.status` type to include DECLINED/CANCELLED; explicit status mapping (no catch-all → COMPLETED); excluded from potential-earnings | `types.ts` + `ConsultationSchedule.tsx` | tsc clean (root cause was the narrow type union) ✅ |

## Verification
- `npx tsc --noEmit` → **0 errors** (baseline was 0; stayed 0).
- Live API tests via session cookies (learner/tentor): M2 403, M3 scoped, M6 403, M7 403, M5 reason saved + default. Temp rows cleaned up.
- DB schema confirmed (live): `users.cvurl/rejectreason/experience/registerdate`, `transactions` real cols, `mentor_blocked_days` snake_case, `consultations.studentrating/cancelreason`.

## Files changed (mine — +280/-38)
- `server/routes/community.routes.ts` (M3, M5)
- `server/routes/learnerProfile.routes.ts` (M2 — consultations + transactions)
- `server/routes/mentoring.routes.ts` (M6, M7)
- `src/tentor/components/consultation/ConsultationSchedule.tsx` (M1, M4)
- `src/tentor/components/consultation/types.ts` (M1 — widen status union)
- `src/locales/{en,id}/tentor.json` (M4 — decline modal i18n keys)

## Not done / out of scope
- **Old `Consultation.tsx` tab** still coexists with new `Mentoring` tab in `LearnerApp.tsx:462` — cleanup is a separate product decision (not touched).
- **Full QA script re-run** (`mentoring_qa_e2e.sh`) — not run (30s tool limit + WSL/docker access); recommend user re-run in their env for full regression. Targeted live tests above cover all fixed bugs.
- **Commit** — held pending explicit user permission (per plan). Working tree also contains pre-existing Hermes uncommitted changes (init.ts, MentorCalendar, Dashboard, etc.) — decide whether to commit my fixes alone or bundle.

## Bonus note (regression spotted, not fixed)
`ConsultationSchedule.tsx:50` externalSelected path still hardcodes `studentAvatar: 'https://picsum.photos/...'` (the fetchConsultations path at line ~76 correctly uses `item.avatar`). Minor dummy-data residue from before the status report's avatar fix. Flag for follow-up.
