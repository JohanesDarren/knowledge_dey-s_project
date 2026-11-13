# 🔧 Handoff to Hermes — Mentoring Module Fixes

**From:** Buffy (QA) | **Branch:** `afdikk` @ `aac4aed`
**Full report:** `mentoring_qa_report.md` (same folder) | **Re-run QA:** `mentoring_qa_e2e.sh` + `mentoring_qa_flow5.sh`
**DB:** `jagoai_postgres` / `jago_ai_school` (columns verified live via `information_schema` — trust the DB over code)

> **Verdict:** NOT production-ready. Happy path (book → approve → complete → rate) works. The 5 critical + 3 high bugs below must be fixed. Do the P0 block first, then P1, then P2.

---

## 🔴 P0 — CRITICAL (blocking)

### C1. Learner Cancel → 500 (`COLLATE ""` syntax error)
- **File:** `server/routes/mentoring.routes.ts:346`
- **Bug:** `UPDATE consultations SET status = ? COLLATE "", cancelReason = ?, ...` → Postgres error `zero-length delimited identifier`.
- **Fix:** Delete `COLLATE ""` → `UPDATE consultations SET status = ?, cancelReason = ?, cancelledBy = ?, cancelledAt = NOW() WHERE id = ?`

### C2. Refund INSERT uses non-existent columns (silently fails)
- **File:** `server/routes/mentoring.routes.ts:367` (inside cancel handler, wrapped in silent `catch {}`)
- **Bug:** `INSERT INTO transactions (id, userId, type, amount, status, description, referenceId, createdAt)` — real table columns are `id, referenceid, username, useremail, category, grossamount, platformfee, mentorshare, mentorname, status, date, courseid`.
- **Fix:** Map to real columns, e.g. `INSERT INTO transactions (id, referenceid, username, useremail, category, grossamount, platformfee, mentorshare, mentorname, status, date) VALUES (...)`. Set `category='REFUND'`, `grossamount` = 80% of session price, `mentorname` = mentor. Remove the swallow or log errors.

### C3. Admin Mentor Approval page → 500 (pending-mentors)
- **File:** `server/routes/mentoring.routes.ts:608`
- **Bug:** `SELECT ... cvUrl, internalNotes, createdAt ...` — `cvurl` and `createdat` columns **do not exist** in `users`.
- **Fix:** Either (a) `ALTER TABLE users ADD COLUMN cvurl TEXT, ADD COLUMN createdat TIMESTAMP` (+ `rejectreason TEXT` for C4), or (b) use existing columns (`internalnotes`, `registerdate`). Check what exists first.

### C4. Admin REJECT → 500 (`rejectreason` missing)
- **File:** `server/routes/mentoring.routes.ts:641`
- **Bug:** writes `rejectReason` column that doesn't exist.
- **Fix:** Same ALTER as C3 (`ADD COLUMN rejectreason TEXT`) or store reason in `internalnotes`. Approve path already works — don't break it.

### C5. Admin app does not compile (duplicate import)
- **File:** `src/admin/components/layout/Sidebar.tsx` lines **6** and **25** both `import { ... UserCheck ... } from 'lucide-react'` → `TS2300 Duplicate identifier`.
- **Fix:** Merge into one import; remove the second `UserCheck` (keep `UserCheckCircle` if used). Verify with `npx tsc --noEmit`.

---

## 🟠 P1 — HIGH

### H1. Double-rating allowed (guard never fires)
- **File:** `server/routes/mentoring.routes.ts:476`
- **Bug:** checks `rows[0].studentRating` (camelCase) but driver returns lowercase `studentrating`.
- **Fix:** Use `rows[0].studentrating`. Re-test EC4 (second rating must → 409).

### H2. No double-booking / slot-conflict detection
- **File:** `server/routes/learnerProfile.routes.ts:284` (`POST /api/consultations`)
- **Bug:** no check for existing SCHEDULED/APPROVED session on same date/time → same slot books twice (201 twice).
- **Fix:** Before insert, `SELECT id FROM consultations WHERE userid = $1 AND sessiondate = $2 AND sessiontime = $3 AND status IN ('SCHEDULED','APPROVED')` → return 409 if found.

### H3. Auto-expire never runs (quoted camelCase identifiers)
- **File:** `server/routes/community.routes.ts:239-240`
- **Bug:** queries use `"createdAt"` / `"sessionDate"` but columns are lowercase `createdat` / `sessiondate`; errors swallowed by empty `catch`.
- **Fix:** Use unquoted lowercase `createdat`, `sessiondate`. Then seed-test FLOW 4 (SCHEDULED 3+ days → CANCELLED; APPROVED with past date → CANCELLED).

### H4. Tentor UI fabricates fake 5★ student rating on COMPLETE
- **File:** `src/tentor/components/consultation/ConsultationSchedule.tsx` — `handleComplete` sends `{ status:'COMPLETED', studentRating:{ stars:5, feedback } }`; backend saves it (`mentoring.routes.ts:257-260`).
- **Fix:** Remove `studentRating` from the COMPLETE payload (both UI and/or backend ignore it).

---

## 🟡 P2 — MEDIUM

### M1. DECLINED/CANCELLED show as COMPLETED in tentor schedule
- **File:** `src/tentor/components/consultation/ConsultationSchedule.tsx` status mapping (ternary falls everything non-SCHEDULED/APPROVED/ACCEPTED → `'COMPLETED'`).
- **Fix:** Map `DECLINED`→'DECLINED', `CANCELLED`→'CANCELLED' explicitly.

### M2. IDOR — anyone can read anyone's consultations
- **File:** `server/routes/learnerProfile.routes.ts:210` — `GET /api/users/:userId/consultations` has no ownership check (budi fetched admin's → 200).
- **Fix:** Allow only `userId === req.user.id` unless `req.user.role === 'admin'`.

### M3. Any tentor sees + can act on ALL consultations (M6/M7)
- **File:** `server/routes/community.routes.ts` (`GET /api/tentor/consultations`) + `mentoring.routes.ts` (`PUT .../status`, `.../meeting-link`).
- **Fix:** Scope by `mentorname === req.user.name` (or mentorId). Add same ownership check before status/meeting-link updates.

### M4. Tentor decline has no reason modal
- **File:** `src/tentor/components/consultation/ConsultationSchedule.tsx` — uses `window.confirm()`, never sends `reason`.
- **Fix:** Add a reason input modal; send `reason` in the status call. (Backend already supports it.)

### M5. Decline without reason → `cancelReason` stays NULL
- **File:** `server/routes/mentoring.routes.ts` status handler — only sets `cancelReason` when provided.
- **Fix:** Default to generic message when `status === 'DECLINED' && !reason` (e.g. "Tidak ada alasan diberikan").

---

## ⚪ INFO — decide with product owner (M1 doc mismatch)
- `src/learner/pages/mentoring/Mentoring.tsx` + `MentorDetail.tsx` are **orphaned** (never rendered; only in the `Tab` type union). Real UI = `src/learner/pages/consultation/Consultation.tsx`.
- **Payment QR + Booking Success screens (P3/P4 in test doc) don't exist.** Either wire the new pages or update the test-case doc to the real flow.
- `GET /api/mentors` is AUTH-protected, not PUBLIC (doc wrong — safer, leave as-is).
- Learner topic dropdown has 4 options (doc says 6); time slots are 4 fixed presets, not real availability.

---

## ✅ Already working (do NOT touch)
- Book → approve (meeting link auto-gen) → edit link → complete → rate; decline-with-reason; earnings; RBAC 403/401s; FLOW 5 approve path; 9/11 notification flows (the 2 missing are blocked by C1/C2).

## Validation after fixes
1. `npx tsc --noEmit` — must show **0 errors** in changed files (currently fails on C5).
2. Re-run `bash mentoring_qa_e2e.sh` + `mentoring_qa_flow5.sh` from the FREEBUFF folder — target **34+ PASS / ≤2 FAIL**.
3. Manual spot-checks: learner cancel → CANCELLED + refund row + 2 notifications; admin Mentor Approval renders + approve/reject; tentor DECLINED/CANCELLED badges correct; double-rating → 409; double-booking → 409; stale sessions auto-cancel.
