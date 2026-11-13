# 🧪 QA Report — Mentoring Module (Vibe Test)

**Branch:** `afdikk` | **Commit:** `aac4aed` (Phase 3: Payment QR + booking success + full notification system)
**Test Date:** 2026-08-05
**Tester:** Buffy (QA Agent) — running under Freebuff
**Source Test Cases:** `D:\1. ASET JAGOAI\10. AGENT\HERMES\projects\Mentoring Test Cases.md`

---

## 1. Executive Summary

| Metric | Result |
|:--|:--|
| Endpoints tested (API E2E) | **34 PASS / 20 FAIL** (failures reduced to **12 confirmed bugs** after separating test-script artifacts) |
| Critical bugs (blocking) | **5** |
| High bugs | **3** |
| Medium / doc-mismatch | **6+** |
| Notifications verified (DB) | **9/11 flows confirmed** — the 2 missing are blocked by the cancel bug |
| Post-test DB state | ✅ Clean (restored to baseline; 0 QA rows left) |

### 🔴 Verdict
**NOT production-ready.** The core happy path (book → approve → complete → rate) works end-to-end, but **the learner Cancel/Refund flow is completely broken (500)**, the **Admin Mentor Approval page is completely broken (500)**, **auto-expire never runs**, **double-rating is allowed**, and the **admin app fails to compile** (`UserCheck` duplicate import). The test-case document also describes UI screens (Payment QR, Booking Success, `Mentoring.tsx`/`MentorDetail.tsx`) that **do not exist** in the wired app — the real learner UI is the older `Consultation.tsx` service hub.

---

## 2. Test Environment & Accounts

| Item | Value |
|:--|:--|
| API server | `http://localhost:3005` (200 OK) |
| Web (Vite) server | `http://localhost:3000` (200 OK, `/api` proxied → 3005) |
| Database | `jagoai_postgres` / `jago_ai_school` (PostgreSQL, live schema as source of truth) |
| Working tree | clean, on `afdikk` |

| Role | Account | ID | Notes |
|:--|:--|:--|:--|
| Tentor | mentor.andi@jagoai.com / password123 | tentor1 (Mentor Andi) | ✅ works |
| Learner | budi.s@email.com / password123 | 1 (Budi Santoso) | ✅ works |
| Admin | alex@jagoai.com / jagoai_dev_admin_2026 | 6 (Alex Sterling) | ✅ login works (UI blocked by compile error) |

---

## 3. Methodology

1. **Code inventory** — all 14 documented endpoints (E1–E14) located + mounted; RBAC policy (`server/middleware/authorize.ts`) audited.
2. **API E2E** — custom script (`mentoring_qa_e2e.sh`) covering every endpoint incl. happy path, decline, cancel/refund, rating, RBAC negatives, FLOW1–5, EC1–14. Ran twice; artifacts (rate-limit, truncated seed hash, wrong assertion patterns) isolated and fixed.
3. **SQL-level proof** — the exact queries/INSERTs the handlers run were executed directly against the DB to confirm each suspected bug.
4. **UI audit** — component-level review of every page + browser smoke tests (login as learner/tentor/admin, page load, sidebar).
5. **Notification verification** — DB queries for every notification trigger in the doc's matrix.
6. **Cleanup** — all test rows removed; DB verified at baseline.

---

## 4. What WORKS ✅ (verified)

### API / flows
| # | Test | Result |
|:--|:--|:--|
| E1 | `GET /api/mentors` (auth) | ✅ 200, returns Mentor Andi + John Doe |
| E10 | `PUT /api/tentor/availability` | ✅ bulk-replace slots, fee 150000 stored |
| E11 | `GET /api/tentor/slots` | ✅ tentor sees own slot |
| E2 | `GET /api/mentors/tentor1/slots` | ✅ learner sees slot |
| E3 | `POST /api/consultations` | ✅ 201, price auto-picked from slot (150000), PENDING transaction created |
| E4 | `GET /api/users/1/consultations` | ✅ history + SCHEDULED status |
| E7 | `GET /api/tentor/consultations` | ✅ tentor sees request |
| E8 | Approve | ✅ APPROVED + **meeting link auto-generated** |
| E9 | Edit meeting link | ✅ saved |
| E8b | Complete | ✅ COMPLETED |
| E6 | Rate (COMPLETED only) | ✅ 200 |
| EC3 | Rate non-COMPLETED → 409 | ✅ correct |
| FLOW2 | Decline with reason | ✅ DECLINED + reason visible to learner |
| E12 | `GET /api/tentor/earnings` | ✅ responds with totals |
| RBAC | learner→tentor status (403), learner→admin pending-mentors (403), learner→earnings (403), no-auth booking (401) | ✅ all correct |
| FLOW5 | register (no cvUrl) → admin APPROVE | ✅ role→tentor, status→Aktif, approval notification seeded |

### Notifications (DB-verified)
| Trigger | Recipient | ✅ |
|:--|:--|:--|
| Booking "Permintaan Mentoring Baru" | tentor | ✅ |
| "Sesi Konsultasi Terjadwal" | learner | ✅ |
| Approve "Update Sesi Mentoring" + meeting link | learner | ✅ |
| "Meeting Link Dibuat" reminder | tentor | ✅ |
| Decline "Update Sesi Mentoring" | learner | ✅ |
| Complete "Update Sesi Mentoring" | learner | ✅ |
| "Beri Rating Sesi ⭐" reminder | learner | ✅ |
| "Terima Kasih! 🙏" | learner | ✅ |
| "Rating Baru! ⭐" | tentor | ✅ |
| "Pengajuan Mentor Disetujui" | applicant | ✅ |

### UI (browser-verified)
- Learner login → dashboard ✅ (one transient "Invalid hook call" on first load — stale Vite HMR after branch switch; second fresh session loaded cleanly)
- Learner sidebar renders: Beranda, Kursus, Jalur Belajar, Artikel, Acara, Sertifikasi, Diskusi, **Layanan Konsultasi**, Riwayat Transaksi ✅
- `Consultation.tsx` service hub (mentorship browse with search + Generative AI / Computer Vision filters, mentor cards, booking form with date/time/topic/details, audit, mock interview, ticket views) — code-verified complete and rich

---

## 5. 🔴 CRITICAL BUGS (confirmed)

### C1 — Learner Cancel is broken: 500 `zero-length delimited identifier` (FLOW 3, EC2, cancel/refund notifications)
**File:** `server/routes/mentoring.routes.ts:346`
```sql
UPDATE consultations SET status = ? COLLATE "", cancelReason = ?, cancelledBy = ?, cancelledAt = NOW() WHERE id = ?
--                                  ^^^^^^^^^^^^  ← invalid Postgres: zero-length delimited identifier
```
- **API proof:** `PUT /api/consultations/:id/cancel` → `500 {"error":"zero-length delimited identifier at or near \"\"\"\""}`
- **SQL proof:** direct execution of the exact statement fails with the same error.
- **Impact:** learners can NEVER cancel a session. Cancellation notifications, refunds, EC2 (409 on re-cancel), and FLOW 3 all dead.

### C2 — Refund is never created: INSERT references columns that don't exist (FLOW 3)
**File:** `server/routes/mentoring.routes.ts:367` (in cancel handler, wrapped in silent `try/catch`)
```sql
INSERT INTO transactions (id, userId, type, amount, status, description, referenceId, createdAt) VALUES (...)
--                          ^^^^^^ ^^^^ ^^^^^^ ^^^^^^^^^^^ ^^^^^^^^^^^ ^^^^^^^^^^^
```
Live `transactions` columns: `id, referenceid, username, useremail, category, grossamount, platformfee, mentorshare, mentorname, status, date, courseid`.
- **SQL proof:** `column "userid" of relation "transactions" does not exist` — and it's swallowed by `catch {}`, so it fails silently.
- **Impact:** even after C1 is fixed, the 80% refund will still never be written. No refund rows exist for any cancelled session.

### C3 — Admin Mentor Approval page is broken: `GET /api/admin/pending-mentors` → 500 (TC-A1, E13, FLOW 5)
**File:** `server/routes/mentoring.routes.ts:608`
```sql
SELECT id, name, email, bio, expertise, cvUrl, internalNotes, createdAt FROM users WHERE status = 'PENDING_MENTOR'
--                                     ^^^^^          ^^^^^^^^^
```
- `users` table has **no `cvurl` / `createdat` / `rejectreason` columns** (verified against `information_schema`).
- **API proof:** admin `GET /api/admin/pending-mentors` → `500 {"error":"column \"cvurl\" does not exist"}`.
- **Impact:** the entire admin approval dashboard shows an error; admins cannot review applicants.

### C4 — Admin REJECT broken: `column "rejectreason" does not exist` (TC-A1, E14b)
**File:** `server/routes/mentoring.routes.ts:641`
- **API proof:** `PUT /api/admin/mentors/:id/approve {"action":"REJECT",...}` → 500.
- **Impact:** reject-with-reason path dead. (Approve path works — verified role→tentor, status→Aktif.)

### C5 — Admin app does not compile: duplicate `UserCheck` import (P9, P10 unreachable)
**File:** `src/admin/components/layout/Sidebar.tsx` lines 6 **and** 25 both import `UserCheck` from `lucide-react`.
- **Proof:** `tsc --noEmit` → `error TS2300: Duplicate identifier 'UserCheck'`; browser shows Vite error overlay; committed on `afdikk` (worktree clean).
- **Impact:** `/admin` is broken at compile time — Admin Mentoring (P9) and Mentor Approval (P10) cannot render in the browser.

---

## 6. 🟠 HIGH BUGS (confirmed)

### H1 — Double-rating allowed: rating silently overwritten (EC4)
**File:** `server/routes/mentoring.routes.ts:476` — guard checks `rows[0].studentRating` (camelCase), but the DB column is lowercase `studentrating`; driver returns lowercase keys → guard never fires.
- **API proof:** second `PUT /api/consultations/:id/rating` → **200** (doc expects 409).
- **DB proof:** after rating 5★ then 4★, row holds `{"stars": 4, "feedback": "again"}` — first rating was overwritten.

### H2 — No double-booking / slot-conflict detection (EC1, EC14)
**File:** `server/routes/learnerProfile.routes.ts:284` — `POST /api/consultations` never checks for an existing SCHEDULED/APPROVED consultation on the same date/time.
- **API proof:** booking the exact same slot twice → **201 twice** (doc expects 409 / slot unavailable).
- **Impact:** double-booking same slot creates duplicate sessions.

### H3 — Auto-expire never runs (FLOW 4)
**File:** `server/routes/community.routes.ts:239-240` — queries use quoted camelCase identifiers `"createdAt"` and `"sessionDate"`, but columns are lowercase `createdat` / `sessiondate`.
- **SQL proof:** both statements error (`column "createdAt" does not exist`, `column "sessionDate" does not exist`) and are swallowed by an empty `try/catch`.
- **DB proof:** seeded a SCHEDULED session 4 days old + an APPROVED session with past date → after hitting the fetch endpoint, both remained unchanged.
- **Impact:** stale sessions never auto-cancel.

---

## 7. 🟡 MEDIUM / DOC-MISMATCH FINDINGS

### M1 — Test-case doc describes UI that doesn't exist (P1–P4)
- `src/learner/pages/mentoring/Mentoring.tsx` and `MentorDetail.tsx` are **orphaned** — referenced only in the `Tab` type union; **never imported or rendered**.
- The real learner mentoring UI is `Consultation.tsx` (service hub: mentorship / career audit / ticket / mock interview).
- **P3 (Payment + QR screen) and P4 (Booking Success screen) do not exist** — booking submits directly and shows a toast. No QR placeholder, no success step. The doc's TC-L3/L4 cannot pass against the shipped code.

### M2 — Tentor UI fabricates a 5★ student rating on COMPLETE
**File:** `src/tentor/components/consultation/ConsultationSchedule.tsx` `handleComplete` sends `{ status:'COMPLETED', studentRating:{ stars:5, feedback:... } }`, and the backend (`mentoring.routes.ts:257-260`) saves it into `studentrating`.
- **Impact:** marking a session complete auto-writes a fake 5-star student rating, making it appear the student rated. Data integrity issue.

### M3 — DECLINED / CANCELLED sessions display as COMPLETED in tentor UI
**File:** `ConsultationSchedule.tsx` status mapping:
```js
status: item.status === 'SCHEDULED' ? 'PENDING' : item.status === 'APPROVED' ? 'APPROVED'
      : item.status === 'ACCEPTED' ? 'APPROVED' : 'COMPLETED'
```
- DECLINED and CANCELLED fall through to `'COMPLETED'` → wrong badge + wrong actions in the schedule.

### M4 — Tentor decline has no reason modal
- `handleDecline` uses `window.confirm()` and sends no `reason` (doc TC-T1 expects a reason modal + stored reason). Backend supports `reason`, UI never sends it.

### M5 — IDOR: any authenticated user can read anyone's consultations
**File:** `learnerProfile.routes.ts:210` — `GET /api/users/:userId/consultations` has no owner check.
- **Proof:** budi (learner) fetched `/api/users/6/consultations` (admin's) → 200 `[]` instead of 403.

### M6 — `GET /api/tentor/consultations` returns ALL consultations to any tentor
- Handler has no scoping when `tentorName` query is omitted — and the tentor UI calls it **without** the query. Any tentor sees every learner's sessions across all mentors (privacy).

### M7 — Any tentor can act on ANY consultation (BOLA)
- `PUT /api/consultations/:id/status` and `:id/meeting-link` never check that the consultation belongs to the calling tentor (no `targetName === req.user.name` check).

### M8 — EC5: decline without reason → no generic fallback
- Doc: "Accepts empty, defaults to generic." Code only stores `cancelReason` when `reason` is provided → stays `NULL`.

### M9 — Doc/impl mismatches (minor)
- **E1 marked PUBLIC but is AUTH** (401 without login) — arguably safer, doc wrong.
- Learner topic dropdown has **4 options, not 6**; time slots are **4 fixed presets**, not real availability (doc TC-L2).
- EC9 (meeting-link edit on non-APPROVED): UI correctly hides it; API itself has no guard.

### M10 — Booking rate limit 10 / 15 min / user
- Aggressive but working; my own suite tripped it (12 bookings in a window). Not a bug — note for volume testing.

---

## 8. Test Artifacts Isolated (NOT product bugs)

| Artifact | Cause |
|:--|:--|
| Cancel "Sesi tidak ditemukan" in run 2 | 6th booking hit rate limit (429) → test fell back to non-existent ID. The **real** cancel bug is the 500 in run 1 (C1). |
| Register 401 "Tidak terautentikasi" | Test script seeded a truncated bcrypt hash (bash `$` mangling). Fixed with full hash; register-without-cvUrl then succeeded. |
| Auto-expire rows unchanged in script | Real bug H3 (quoted identifiers). |
| "Missing approve notification" run 1 | Wrong assertion pattern (looked for topic in the message; message contains "Link meeting"). Fixed → PASS. |

---

## 9. Severity-Sorted Fix Plan (suggested)

| Prio | Bug | Fix |
|:--|:--|:--|
| P0 | C1 cancel `COLLATE ""` | Remove `COLLATE ""` → `UPDATE consultations SET status = ? , ...` |
| P0 | C2 refund schema | Insert with real columns: `(id, referenceid, username, useremail, category, grossamount, platformfee, mentorshare, mentorname, status, date)` or add missing columns |
| P0 | C3 pending-mentors 500 | Use existing columns (`internalnotes`, `registerdate`) or ALTER TABLE add `cvurl`, `createdat` |
| P0 | C4 reject 500 | Add `rejectreason` column or store reason in `internalnotes` |
| P0 | C5 duplicate `UserCheck` | Remove second import in admin Sidebar |
| P1 | H1 double-rating | Use `rows[0].studentrating` (lowercase) |
| P1 | H2 double-booking | Add overlap check on SCHEDULED/APPROVED before insert |
| P1 | H3 auto-expire | Use lowercase unquoted identifiers `createdat`, `sessiondate` |
| P1 | M2 fake 5★ rating | Don't send `studentRating` from tentor COMPLETE |
| P2 | M3 status mapping | Map DECLINED/CANCELLED explicitly |
| P2 | M5 IDOR | Filter `userId === req.user.id` unless admin |
| P2 | M6/M7 scoping | Add owner/tentor scoping + role checks |
| P2 | M4 reason modal | Add reason input in decline UI |
| P3 | M1 doc vs UI | Either wire `Mentoring.tsx`/`MentorDetail.tsx` or update the test-case doc to the real `Consultation.tsx` flow |

---

## 10. Post-Test Cleanup ✅

All QA rows removed and verified:
```
cons=3 (baseline)  trx=11 (baseline)  slots=0 (baseline)
qa_users=0  qa_cons=0  qa_trx=0  qa_notif=0
```
> Note: parallel agent activity was observed writing to the same DB during the test window (transaction/notification counts fluctuated). Only rows created by this QA run were touched.

## 11. Reusable Artifacts (filed to FREEBUFF)
- `mentoring_qa_e2e.sh` — full API E2E suite (re-run with: `bash mentoring_qa_e2e.sh`)
- `mentoring_qa_flow5.sh` — focused mentor-application regression
- This report: `mentoring_qa_report.md`

---
*End of report — generated by Buffy (Freebuff QA agent) on 2026-08-05.*
