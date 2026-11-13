# Mentoring — Phase A: Pay-after-Approval Flow (Book → Approve → Pay → Meeting Link)

> **Agent:** Cline | **Date:** 2026-08-06 | **Project:** `jagoaischool` | **Branch:** `afdikk`
> **Status:** ✅ Implemented + verified live (backend + frontend, tsc 0). **Uncommitted** (user tests manually).
> **Predecessor plan:** `2026-08-05-mentoring-payment-qr-booking-success.md` (previous: pay-at-booking).
> **Source:** user manual-test feedback item **L7** (+ T2 real-time honor) + approved full-phase plan.

## Goal
Restructure the flow so learners **do NOT pay at booking**. New flow:
`learner books → tentor APPROVES → system notifies learner → learner PAYS (QR) → tentor sets meeting link / honor updates real-time`.

## Backend changes
1. **`server/db/init.ts`**: added `isPaid BOOLEAN DEFAULT FALSE` + `paidAt TIMESTAMPTZ` to `consultations`; bumped `SCHEMA_VERSION` 21→22.
2. **`server/routes/learnerProfile.routes.ts`** `POST /api/consultations`: **removed** immediate transaction creation; reworded learner notification to "Permintaan Sesi Terkirim / menunggu konfirmasi tentor".
3. **`server/routes/mentoring.routes.ts`** NEW `PUT /api/consultations/:id/pay`:
   - Owner (learner) only (403 otherwise).
   - Status must be `APPROVED` (409 otherwise).
   - No double pay (`isPaid` guard → 409).
   - Creates a `COMPLETED` CONSULTATION transaction (so tentor honor updates real-time) + sets `isPaid=true`, `paidAt=NOW()`; notifies tentor "Pembayaran Diterima".
4. **CRITICAL shim fix:** regenerated `server/db/pg/columnCase.generated.ts` via `npm run gen:column-case` so the new `ispaid` column maps to `isPaid` (otherwise the read returned `undefined` and the double-pay guard silently failed — the documented "postgres shim trap").

## Frontend changes
1. **`MentorDetail.tsx`**: `BookingStep` = `'FORM' | 'SUCCESS'`. Submit button → **"Kirim Permintaan Sesi"**. `handleFormSubmit` now POSTs the booking and shows `BookingSuccess` ("awaiting mentor confirmation" — no payment). Removed the inline PAYMENT step + `handlePaymentConfirm`. **Exported `PaymentScreen` and `BookingSuccess`.**
2. **`Mentoring.tsx`** (catalog home): new **"Sesi Disetujui — Menunggu Pembayaran"** section — fetches the learner's `APPROVED && !isPaid && price>0` sessions; "Bayar Sekarang" → `PaymentScreen` (QR) → confirm calls `PUT /:id/pay` → `BookingSuccess` (paid, with `#ORD-…`). Added `user` prop.
3. **`LearnerApp.tsx`**: pass `user={user}` to `<Mentoring>`.

## Verification (all live)
- **tsc --noEmit → 0 errors.**
- Book → no transaction, `SCHEDULED`, price set.
- Pay before approve → **409**; pay twice → **409** (after shim regen).
- Approve → learner `GET consultations` shows `isPaid=false` → "Pay Now" visible.
- Pay → **200** `#ORD-…`, `isPaid=true`, `paidAt` set; transaction `CONSULTATION/COMPLETED`, gross 150000 / platformFee 30000 / mentorShare 120000.
- Vite web 200. Temp rows cleaned up.

## Notes / defer to later phases
- Phase B (2-week window, block past, duration-vs-blocked, block used slots) NOT yet done.
- Phase C (catalog card redesign, specialty filter buttons, detail layout) NOT yet done.
- Phase D (tentor calendar 2-week window, "atur ketersediaan→calendar" button fix, block-with-reason polish) NOT yet done.
- Phase E (custom "Other" topic) NOT yet done.
- Vibe-test doc (`Mentoring Module Test Cases.md`) needs updating for the new book→approve→pay flow (PAY-5/Pay semantics changed).
- Meetings: tentor can set meeting link on APPROVED sessions (unchanged) — honor reflects paid sessions via EarningsWallet.
