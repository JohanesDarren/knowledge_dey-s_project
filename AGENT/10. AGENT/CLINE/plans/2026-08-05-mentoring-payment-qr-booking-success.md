# Mentoring — Payment QR + Booking Success Screens

> **Agent:** Cline | **Date:** 2026-08-05 | **Project:** `jagoaischool` | **Branch:** `afdikk`
> **Status:** ✅ Implemented + verified (tsc 0 + live smoke). **Not committed** (user testing manually).
> **File:** `src/learner/pages/mentoring/MentorDetail.tsx` (only this file changed)

## Goal
Complete the missing Payment QR + Booking Success screens — the largest remaining mentoring feature gap,
matching the user's original B1/B2 design intent:
- **B1:** learner pays first (QR), then gets a payment-success info page.
- **B2:** after booking, learner sees payment-success info + a "back to homepage" button.
- **K1:** booking auto-expires after 3 days if tentor doesn't approve. · **H2:** payment is manually confirmed by admin.

## What already existed (from prior Hermes catalog-redesign work)
`MentorDetail.tsx` had a full 3-step flow wired: `FORM → PAYMENT → SUCCESS`.
`handlePaymentConfirm` → `POST /api/consultations` (returns `{success, id}`; creates consultation + `#ORD-<id>.slice(-6)` PENDING transaction + notifications). `BookingSuccess` component existed.

## Gaps found
1. QR `src="/assets/images/qr-placeholder.png"` → file does NOT exist (real asset is `/qris_jagoai.png`) → always fell back to SVG.
2. No real QR generation (despite `qrcode` + `@types/qrcode` deps being installed).
3. Fallback omitted the TC-L3 "file path hint".
4. Success screen had no order id, and no tentor-approval / 3-day-expiry note.

## Changes (all in `MentorDetail.tsx`)
- `import * as QRCode from 'qrcode';`
- **PaymentScreen**: `useState qrUrl + ref`; `useEffect` → `QRCode.toDataURL(payload, {width:256, margin:1, color})` where payload =
  `JagoAI School - Mentoring Payment | Mentor | Tanggal+Waktu | Topik | Biaya | Ref (MENT-...)`. Renders generated QR; fallback chain: `/qris_jagoai.png` → inline SVG `public/qris_jagoai.png` path hint. Added amount + Ref + a 3-step "How to pay" guide.
- **Main**: `orderId` state; `handlePaymentConfirm` parses `{ id }` from response.
- **BookingSuccess**: `orderId` prop → shows `#ORD-{orderId.slice(-6)}`; amber note: awaiting tentor confirmation + 3-day auto-cancel + manual payment confirmation by admin.

## Verification
- `npx tsc --noEmit` → **0 errors**.
- Live: learner login → `POST /api/consultations` → **201** `{success,id}` → orderRef `#ORD-812472`; web server (Vite HMR) 200; temp row cleaned up.
- Full visual/manual check pending user (dev: `http://localhost:3000`, learner budi, mentor Mentor Andi).

## Out of scope / follow-ups
- No real payment gateway — QR encodes payment *intent* (demo); admin confirms manually (per H2). A real Midtrans/Xendit (QRIS) integration would generate an order server-side and return a payable QRIS string.
- No QR expiry countdown (intentionally omitted — demo flow, avoid locking the user out).
- Old `Consultation.tsx` tab still coexists (separate cleanup decision).
- Full `mentoring_qa_e2e.sh` regression not run here (30s tool limit / WSL-docker); user re-runs in their env.
