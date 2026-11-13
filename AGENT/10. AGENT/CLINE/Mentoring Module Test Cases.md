# Mentoring Module — Vibe Test Cases (Cline)

## Branch: `afdikk` | Workspace: `D:\1. ASET JAGOAI\2. VIBE CODED\jagoaischool` | Last work verified: 2026-08-05

> **Prepared by:** Cline agent · **Run by:** vibe-test agent
> **Scope of this run:** (A) P2 QA fixes — status mapping, decline-reason modal/flow, IDOR, tentor BOLA (scoping/ownership); (B) NEW Payment QR + Booking Success screens.
> These are the cases the tester must cover. Mark **Result** on each. Cross-check DB via the container when specified.
> Nothing is committed/pushed yet — the working tree contains the changes under test.

---

## 1. WHAT CHANGED (under test)

| # | Change | Where | Bug/Feature |
|:--|:---|:---|:---|
| 1 | GET `/api/users/:userId/consultations` + `/transactions` now require ownership (owner or admin) | `server/routes/learnerProfile.routes.ts` | **M2 IDOR** |
| 2 | GET `/api/tentor/consultations` now force-scoped to logged-in tentor (admin may view all/filter) | `server/routes/community.routes.ts` | **M3 BOLA** |
| 3 | PUT `/api/consultations/:id/status` now requires mentor ownership or admin | `server/routes/mentoring.routes.ts` | **M6 BOLA** |
| 4 | PUT `/api/tentor/consultations/:id/meeting-link` now requires mentor ownership or admin | `server/routes/mentoring.routes.ts` | **M7 BOLA** |
| 5 | Decline persists `cancelReason` (frontend's real path) + default "Ditolak oleh tentor" + reason in notification | `server/routes/community.routes.ts` | **M5** |
| 6 | Decline now opens a **reason-input modal** (was `window.confirm`), sends `{status:'DECLINED', reason}` | `src/tentor/.../ConsultationSchedule.tsx` + `en/id/tentor.json` | **M4** |
| 7 | DECLINED/CANCELLED no longer rendered as COMPLETED (status union widened) | `src/tentor/.../ConsultationSchedule.tsx` + `types.ts` | **M1** |
| 8 | **Payment screen** now shows a **generated scannable QR** per booking (amount + Ref + how-to-pay), fallback to `/qris_jagoai.png` | `src/learner/pages/mentoring/MentorDetail.tsx` | Payment QR |
| 9 | **Booking Success** screen shows Order ID `#ORD-xxxxxx` + tentor-approval / 3-day-expiry / manual-payment note | `src/learner/pages/mentoring/MentorDetail.tsx` | Booking Success |

---

## 2. TEST ACCOUNTS

| Role | Email | Password | Notes |
|:---|:---|:---|:---|
| **Learner** | budi.s@email.com | password123 | id=1, Budi Santoso |
| **Tentor** | mentor.andi@jagoai.com | password123 | id=tentor1, name="Mentor Andi" |
| **Instructor (other tentor)** | — (John Doe) | — | id=5, role=instructor, name="John Doe" — used only for cross-tentor (403) security tests |
| **Admin** | alex@jagoai.com | jagoai_dev_admin_2026 | id=6 |

---

## 3. ENVIRONMENT

```bash
# Dev servers (must be up)
#   API  : http://localhost:3005/api   (rookie: /api/mentors returns 401 without auth — that's expected)
#   Web  : http://localhost:3000
#   DB   : docker exec jagoai_postgres psql -U jagoai -d jago_ai_school

# Login + save cookie (bash) — mirror in the curl examples below
curl -s -m 8 -c /tmp/cookies.txt -H 'Content-Type: application/json' \
  -d '{"email":"budi.s@email.com","password":"password123"}' http://localhost:3005/api/auth/login
```

---

## 4. APPLICATION MAP (relevant to this run)

| # | Route / method | Path | Role | Notes |
|:--|:---|:---|:---|:---|
| P2 | UI | Mentor Detail + Booking (FORM→PAYMENT→SUCCESS) | learner | `MentorDetail.tsx` — payment & success are embedded steps |
| P6 | UI | `ConsultationSchedule.tsx` | tentor | decline modal + status badges |
| E3 | POST | `/api/consultations` | AUTH | creates consultation (SCHEDULED) + PENDING transaction; returns `{success, id}` |
| E4 | GET | `/api/users/:userId/consultations` | AUTH(owner/admin) | **M2** |
| E7 | GET | `/api/tentor/consultations` | tentor/admin | **M3** |
| E8 | PUT | `/api/tentor/consultations/:id/status` | tentor/admin | DECLINE reason (**M4/M5**) |
| E8b | PUT | `/api/consultations/:id/status` | owner/admin | duplicate status endpoint (**M6** guard added) |
| E9 | PUT | `/api/tentor/consultations/:id/meeting-link` | owner/admin | **M7** |
| E5 | PUT | `/api/consultations/:id/cancel` | owner | 80% refund flow |

---

## 5. TEST CASES — PAYMENT QR SCREEN (P2 → PAYMENT step)

### PAY-1 — Payment screen opens with a real scannable QR
**Role/Page:** learner, Mentoring → Mentor Andi → fill booking form → click **"Lanjut ke Pembayaran"**
**Steps:**
1. Login as learner (budi). Open Mentoring → click Mentor Andi.
2. Pick a date + time (e.g. next available slot), topic, details. Click **"Lanjut ke Pembayaran"**.
3. Observe the right panel.
**Expected:**
- [ ] Payment screen shows **Order Summary** (left) + **"Scan QR Code untuk Membayar"** panel (right).
- [ ] A **QR code image is actually rendered** (generated on the fly — not the old blank/dashed placeholder).
- [ ] Amount shown under the QR matches the session fee (e.g. `Rp 150.000`).
- [ ] A **`Ref: MENT-...`** is shown (unique per booking).
- [ ] A **3-step "How to pay"** guide is visible (1. Scan QR, 2. Pay amount, 3. Click Confirm Payment).
- [ ] The QR is scannable → decoding it reveals text containing mentor name, session, amount, and the `Ref`.
**Result:** PASS / FAIL — notes: ______

### PAY-2 — QR is unique per booking
**Steps:**
1. Do PAY-1 for one session (note the `Ref`).
2. Go back ("← Kembali"), change the time/mentor, go to payment again.
**Expected:**
- [ ] The `Ref` differs between the two payments (new QR generated per booking — not a static shared image).
**Result:** PASS / FAIL — notes: ______

### PAY-3 — Fallback when QR/image unavailable
**Steps:**
1. (Optional, env-only) temporarily rename `public/qris_jagoai.png` OR block `qrcode` generation (if practical), then reload the payment step.
**Expected:**
- [ ] If the generated QR fails, the screen falls back to `/qris_jagoai.png`; if that asset is also missing, an inline QR placeholder SVG + a **file-path hint** (`public/qris_jagoai.png`) is shown. No blank white box.
- [ ] Restore the asset after this test.
**Result:** PASS / FAIL — notes: ______

### PAY-4 — "Batal" returns to the booking form (state preserved)
**Steps:**
1. Fill the form; proceed to payment; click **"Batal"** (left button).
**Expected:**
- [ ] Returns to the FORM step with date/time/topic/details still selected (no data loss).
**Result:** PASS / FAIL — notes: ______

### PAY-5 — "Konfirmasi Pembayaran" creates the booking (API level)
**Steps:**
1. Login as learner (budi). `POST /api/consultations`:
```bash
curl -s -m 10 -b /tmp/cookies.txt -X POST http://localhost:3005/api/consultations \
  -H 'Content-Type: application/json' \
  -d '{"type":"MENTORSHIP","targetName":"Mentor Andi","topic":"Payment smoke","details":"test","sessionDate":"2026-09-20","sessionTime":"09:00 - 10:00 WIB"}'
```
**Expected:**
- [ ] HTTP **201** with body `{"success":true,"id":"cons_..."}`.
- [ ] DB: `consultations` row created with `status='SCHEDULED'` and `price` set.
- [ ] DB: a `transactions` row exists with `category='CONSULTATION'`, `status='PENDING'`, `mentorname='Mentor Andi'`, `referenceid='#ORD-<last6 of cons id>'`.
- [ ] A learner notification is created ("Sesi Konsultasi Terjadwal") and a tentor notification ("Permintaan Mentoring Baru").
**Result:** PASS / FAIL — notes: ______

### PAY-6 — Booking Success screen shows recap + Order ID + approval note
**Role/Page:** learner, after confirming payment
**Steps:** Complete PAY-5 via the UI (or confirm payment → success screen loads).
**Expected:**
- [ ] Heading **"Booking Berhasil!"** with green check icon.
- [ ] Recap shows Mentor, Tanggal, Waktu, Topik, Biaya.
- [ ] **Order ID row** shows `#ORD-xxxxxx` (6 chars, matches the transaction referenceId from PAY-5).
- [ ] Amber note: **"Menunggu Konfirmasi Tentor"** — texts that the session awaits approval, auto-cancels if not approved in 3 days, and payment is confirmed manually by admin.
- [ ] Button **"Kembali ke Beranda"** exists.
**Result:** PASS / FAIL — notes: ______

### PAY-7 — Success screen "Back to Homepage" returns to Mentoring list
**Steps:** On success screen click **"← Kembali ke Beranda"** (bottom button).
**Expected:**
- [ ] Returns to the Mentoring catalog (mentor list), not a broken/blank page.
**Result:** PASS / FAIL — notes: ______

### PAY-8 — Blocked time is rejected
**Steps:**
1. As tentor: block a day/hour (via tentor calendar or the blocked-days API).
2. As learner: try to book that exact hour.
**Expected:**
- [ ] Backend `POST /api/consultations` returns **409** with a message containing `BLOCKED_TIME`, and **no** consultation row is created. The UI shows the friendly blocked-time error.
**Result:** PASS / FAIL — notes: ______

### PAY-9 — Double-booking (same slot) is rejected
**Steps:** Book the same tentor + date + time twice (as learner, or by seeding one existing SCHEDULED session then booking same slot).
**Expected:**
- [ ] Second attempt → **409** (slot-conflict check on `SCHEDULED`/`APPROVED`); UI shows the friendly decline/conflict screen. Only one row exists.
**Result:** PASS / FAIL — notes: ______

---

## 6. TEST CASES — DECLINE FLOW + STATUS MAPPING (tentor)

### DLN-1 — Decline opens the reason modal (not a browser `confirm`)
**Role/Page:** tentor (mentor.andi), P6 Consultation Schedule
**Steps:**
1. Ensure there's a PENDING (SCHEDULED) session from a learner (book one as learner first, or seed).
2. As tentor, in Consultation Schedule click the PENDING session's **"Tolak / Rejadwal"** button.
**Expected:**
- [ ] A **modal** opens with a reason textarea + "Tolak Sesi" + "Batal" buttons (NO native `window.confirm` popup).
- [ ] Modal heading "Tolak Sesi Bimbingan" and reason label "Alasan Penolakan".
**Result:** PASS / FAIL — notes: ______

### DLN-2 — Decline with reason persists `cancelReason`
**Steps:**
1. In the decline modal, type a reason (e.g. `Jadwal bentrok`) → click **"Tolak Sesi"**.
**Expected:**
- [ ] Session becomes `DECLINED`.
- [ ] DB: `consultations.cancelreason = 'Jadwal bentrok'`, `cancelledby = 'TENTOR'`, `cancelledat` set (NOT NULL).
- [ ] A learner notification ("Update Sesi Mentoring" / "ditolak") is created, **including the reason** in the message.
- [ ] UI toast "Permintaan bimbingan … telah dikesampingkan."
**Result:** PASS / FAIL — notes: ______

### DLN-3 — Decline with NO reason defaults to generic
**Steps:** Decline a session leaving the reason blank.
**Expected:**
- [ ] DB: `cancelreason = 'Ditolak oleh tentor'` (never NULL), `cancelledby = 'TENTOR'`.
**Result:** PASS / FAIL — notes: ______

### DLN-4 — API: decline with reason (E8)
```bash
curl -s -m 10 -b /tmp/cookies_t.txt -X PUT http://localhost:3005/api/tentor/consultations/<id>/status \
  -H 'Content-Type: application/json' -d '{"status":"DECLINED","reason":"Jadwal bentrok"}'
```
**Expected:**
- [ ] 200; DB `cancelreason='Jadwal bentrok'`.
**Result:** PASS / FAIL — notes: ______

### MAP-1 — DECLINED / CANCELLED no longer render as COMPLETED
**Role/Page:** tentor, P6 Consultation Schedule
**Steps:**
1. Create/seed one `DECLINED` and one `CANCELLED` session for mentor.andi.
2. Load the tentor Consultation Schedule (filter = ALL).
**Expected:**
- [ ] The DECLINED session shows a **red** border/state, NOT green/emerald "Sesi Selesai"; it has **no** "Selesai (Honor Cair)" treatment nor a rating block.
- [ ] The CANCELLED session likewise shows as cancelled (red), not completed.
- [ ] `completedCount` and "Selesai" filter do NOT include the DECLINED/CANCELLED rows; they're not counted in "potential earnings".
**Result:** PASS / FAIL — notes: ______

---

## 7. TEST CASES — SECURITY (IDOR & BOLA) — cross-role 403s

> Setup note: to test cross-*tentor* ownership you need a session owned by a DIFFERENT tentor.
> Seed one targeting **John Doe** (instructor) before running SEC-3/SEC-4:
```sql
INSERT INTO consultations (id,userid,type,targetname,topic,details,sessiondate,sessiontime,status,price)
VALUES ('cons_sec_john','1','MENTORSHIP','John Doe','SEC test','x','2026-09-25','10:00','SCHEDULED',100000);
```

### SEC-1 — Learner reads OWN consultations (M2 owner path)
```bash
curl -s -m 10 -b /tmp/cookies.txt -o /dev/null -w '%{http_code}\n' http://localhost:3005/api/users/1/consultations
```
**Expected:** **200** (budi reading budi's own = OK).
**Result:** PASS / FAIL — notes: ______

### SEC-2 — Learner CANNOT read ANOTHER user's consultations (M2 IDOR)
```bash
curl -s -m 10 -b /tmp/cookies.txt -o /dev/null -w '%{http_code}\n' http://localhost:3005/api/users/6/consultations
```
> `6` = admin Alex — a user budi does NOT own.
**Expected:** **403**. (Also confirm unauth/no-cookie call → **401**.)
**Result:** PASS / FAIL — notes: ______

### SEC-3 — Tentor CANNOT change ANOTHER tentor's status (M6)
```bash
curl -s -m 10 -b /tmp/cookies_t.txt -X PUT http://localhost:3005/api/consultations/cons_sec_john/status \
  -H 'Content-Type: application/json' -d '{"status":"APPROVED"}'
```
> mentor.andi tries to APPROVE John Doe's session via the duplicate status endpoint.
**Expected:** **403** (Anda bukan mentor sesi ini). John Doe's row stays `SCHEDULED`.
**Result:** PASS / FAIL — notes: ______

### SEC-4 — Tentor CANNOT edit ANOTHER tentor's meeting link (M7)
```bash
curl -s -m 10 -b /tmp/cookies_t.txt -X PUT http://localhost:3005/api/tentor/consultations/cons_sec_john/meeting-link \
  -H 'Content-Type: application/json' -d '{"meetingLink":"https://evil.example.com/x"}'
```
**Expected:** **403**; `meetinglink` unchanged.
**Result:** PASS / FAIL — notes: ______

### SEC-5 — Tentor sees ONLY their own consultations (M3 scoping)
```bash
curl -s -m 10 -b /tmp/cookies_t.txt http://localhost:3005/api/tentor/consultations | jq 'map(.targetName) | unique'
```
**Expected:**
- [ ] Result is a single-element array `["Mentor Andi"]` (John Doe's `cons_sec_john` row and any other tentor rows are NOT returned).
- [ ] Even calling without `?tentorName=` it stays scoped to mentor.andi.
**Result:** PASS / FAIL — notes: ______

### SEC-6 — Owner still works (no regressions)
- As mentor.andi, PUT status + meeting-link on a **Mentor Andi** session → **200** (owner allowed).
- As budi, `GET /api/users/1/consultations` → **200**.
**Result:** PASS / FAIL — notes: ______

---

## 8. TEST CASES — FULL LIFECYCLE REGRESSION (happy path)

> Verifies the P2/feature changes did not break the core book → approve → complete → rate flow.

### FLOW-1 — Book (learner) → result is SCHEDULED + PENDING transaction
Step: learner books via API or UI.
**Expected:** consultation `SCHEDULED`; transaction `PENDING` (`category='CONSULTATION'`).
**Result:** PASS / FAIL — notes: ______

### FLOW-2 — Approve (tentor) → APPROVED + auto meeting link
```bash
curl -s -m 10 -b /tmp/cookies_t.txt -X PUT http://localhost:3005/api/tentor/consultations/<id>/status \
  -H 'Content-Type: application/json' -d '{"status":"APPROVED"}'
```
**Expected:** 200; status `APPROVED`; `meetinglink` auto-filled; learner notified ("disetujui" + link).
**Result:** PASS / FAIL — notes: ______

### FLOW-3 — Edit meeting link (tentor, owner)
```bash
curl -s -m 10 -b /tmp/cookies_t.txt -X PUT http://localhost:3005/api/tentor/consultations/<id>/meeting-link \
  -H 'Content-Type: application/json' -d '{"meetingLink":"https://meet.google.com/abc-defg-hij"}'
```
**Expected:** 200; `meetinglink` updated.
**Result:** PASS / FAIL — notes: ______

### FLOW-4 — Complete (tentor) → COMPLETED + rating reminder
```bash
curl -s -m 10 -b /tmp/cookies_t.txt -X PUT http://localhost:3005/api/tentor/consultations/<id>/status \
  -H 'Content-Type: application/json' -d '{"status":"COMPLETED"}'
```
**Expected:** 200; status `COMPLETED`; learner notified + "Beri Rating Sesi ⭐". (Confirm NO `studentRating` is injected by the tentor's Complete — the backend must not fabricate a 5-star.)
**Result:** PASS / FAIL — notes: ______

### FLOW-5 — Rate (learner, owner)
```bash
curl -s -m 10 -b /tmp/cookies.txt -X PUT http://localhost:3005/api/consultations/<id>/rating \
  -H 'Content-Type: application/json' -d '{"stars":5,"feedback":"Sangat membantu!"}'
```
**Expected:** 200; `studentrating` stored as JSON; both learner + tentor notified. Second rating attempt → **409**.
**Result:** PASS / FAIL — notes: ______

### FLOW-6 — Cancel (learner, owner) → CANCELLED + 80% refund
```bash
curl -s -m 10 -b /tmp/cookies.txt -X PUT http://localhost:3005/api/consultations/<id>/cancel \
  -H 'Content-Type: application/json' -d '{"reason":"Perubahan jadwal"}'
```
**Expected:** 200; status `CANCELLED`, `cancelreason='Perubahan jadwal'`, `cancelledby='LEARNER'`; a `transactions` row with `category='REFUND'`, `grossamount` = 80% of price, `status='COMPLETED'`; tentor notified ("Sesi Dibatalkan") + learner notified ("Refund Diproses"). **No `COLLATE ""` SQL error (P0 C1 regression).**
**Result:** PASS / FAIL — notes: ______

---

## 9. API QUICK REFERENCE (bash)

```bash
# 0. Logins
curl -s -m 8 -c /tmp/cookies.txt  -H 'Content-Type: application/json' -d '{"email":"budi.s@email.com","password":"password123"}'            http://localhost:3005/api/auth/login   # learner
curl -s -m 8 -c /tmp/cookies_t.txt -H 'Content-Type: application/json' -d '{"email":"mentor.andi@jagoai.com","password":"password123"}' http://localhost:3005/api/auth/login   # tentor
curl -s -m 8 -c /tmp/cookies_a.txt -H 'Content-Type: application/json' -d '{"email":"alex@jagoai.com","password":"jagoai_dev_admin_2026"}' http://localhost:3005/api/auth/login # admin

# Book (E3) → 201 {success,id}
curl -s -b /tmp/cookies.txt -X POST http://localhost:3005/api/consultations -H 'Content-Type: application/json' \
  -d '{"type":"MENTORSHIP","targetName":"Mentor Andi","topic":"Vibe test","details":"x","sessionDate":"2026-09-20","sessionTime":"10:00 - 11:00 WIB"}'

# Owner consultations (E4, M2)
curl -s -o /dev/null -w '%{http_code}\n' -b /tmp/cookies.txt http://localhost:3005/api/users/1/consultations
curl -s -o /dev/null -w '%{http_code}\n' -b /tmp/cookies.txt http://localhost:3005/api/users/6/consultations   # expect 403

# Tentor list (E7, M3) + nickname scoping
curl -s -b /tmp/cookies_t.txt http://localhost:3005/api/tentor/consultations | jq

# Tentor status (E8 / E8b, M4-M6)
curl -s -b /tmp/cookies_t.txt -X PUT http://localhost:3005/api/tentor/consultations/<id>/status -H 'Content-Type: application/json' -d '{"status":"DECLINED","reason":"sibuk"}'

# Meeting link (E9, M7)
curl -s -b /tmp/cookies_t.txt -X PUT http://localhost:3005/api/tentor/consultations/<id>/meeting-link -H 'Content-Type: application/json' -d '{"meetingLink":"https://meet.google.com/abc"}'
```

---

## 10. RESULTS SUMMARY (fill after run)

| Area | Test IDs | Passed | Failed | Notes |
|:---|:---|:---:|:---:|:---|
| Payment QR | PAY-1 … PAY-4 | __ | __ | generated QR, uniqueness, fallback, cancel |
| Booking create | PAY-5 … PAY-9 | __ | __ | 201 + rows, success screen, back, blocked/double |
| Decline flow / mapping | DLN-1 … DLN-4, MAP-1 | __ | __ | reason modal + persist + default + status badges |
| Security | SEC-1 … SEC-6 | __ | __ | IDOR 403, BOLA 403s, scoping |
| Lifecycle regression | FLOW-1 … FLOW-6 | __ | __ | book→approve→complete→rate→cancel |
| **TOTAL** | 24 cases | __ | __ | |

---

## 11. NOTIFICATION VERIFICATION (relevant to this run)

| Trigger | Recipient | Title | Contains |
|:---|:---|:---|:---|
| Learner books | Learner | "Sesi Konsultasi Terjadwal" | "dijadwalkan" |
| Learner books | Tentor | "Permintaan Mentoring Baru" | session topic |
| Tentor APPROVE | Learner | "Update Sesi Mentoring" | "disetujui" + meeting link |
| Tentor DECLINE | Learner | "Update Sesi Mentoring" | "ditolak" (+ reason if given) |
| Tentor COMPLETE | Learner | "Update Sesi Mentoring" | "selesai" |
| Tentor COMPLETE | Learner | "Beri Rating Sesi ⭐" | rating reminder |
| Learner RATES | Learner/Tentor | "Terima Kasih! 🙏" / "Rating Baru! ⭐" | star count |
| Learner CANCELS | Learner/Tentor | "Refund Diproses" / "Sesi Dibatalkan" | 80% amount / topic |
| Auto-expire | (none) | SYSTEM `cancelReason` | reason stored in DB |

---

## 12. QUICK SMOKE (2 minutes)

```bash
1. curl -s http://localhost:3005/api/mentors            # 401 without auth (expected)
2. curl -s -o /dev/null -w '%{http_code}\n' http://localhost:3000   # 200 (Vite up)
3. Login learner → /learner Mentoring → Mentor Andi → booking form → "Lanjut ke Pembayaran" → QR renders
4. Login tentor (mentor.andi) → /tentor Consultation Schedule loads
5. Book (learner) → Approve (tentor) → status APPROVED
```

---

## 13. POST-TEST CLEANUP

```sql
-- Remove seeded test rows (adjust ids/topics to what this run used)
DELETE FROM consultations WHERE id LIKE 'cons_sec_%' OR topic IN ('Vibe test','Payment smoke','SEC test','Payment QR smoke test');
DELETE FROM consultations WHERE topic LIKE 'Vibe test%' OR topic LIKE 'Payment smoke%';
DELETE FROM transactions WHERE category='CONSULTATION' AND username='Budi Santoso' AND date = to_char(current_date,'Mon DD YYYY');
DELETE FROM transactions WHERE category='REFUND' AND useremail LIKE 'bud%';
DELETE FROM notifications WHERE title IN ('Sesi Konsultasi Terjadwal','Permintaan Mentoring Baru','Refund Diproses');
```

---

## 14. KNOWN NOTES / EXPECTATIONS FOR THE TESTER

- **Payment QR is a DEMO QR** (no real gateway). It encodes payment *intent* (mentor/session/amount/Ref) so it is scannable but not a live Midtrans/Xendit QRIS. Payment is **confirmed manually by admin** (per design). Do NOT fail on this.
- The **payment-screen `Ref`** differs from the **final Order ID** (`#ORD-…` shown after booking). That is by design (QR encodes pre-order intent; the order is created on "Confirm Payment").
- **Cross-tentor 403 tests need a John Doe session** — seed via the SQL in §7 before SEC-3/SEC-4.
- All changes are in the **working tree only (uncommitted)** — confirm that's what you want to test. tsc `--noEmit` = 0 errors as of writing.
- If a case's numbered `curl` id placeholder (`<id>`) is used, replace it with the real consultation id from the booking response.

