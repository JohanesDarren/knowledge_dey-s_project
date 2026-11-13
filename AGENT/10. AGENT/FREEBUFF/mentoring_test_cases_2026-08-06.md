# 🧪 Mentoring Module — Test Cases for Agent Handoff (2026-08-06)

> **For:** the next coding/testing agent (Hermes or any other) — execute these and report results.
> **Status baseline:** all cases below were **verified passing** by Buffy on 2026-08-06 (59/59 QA + manual probes).
> If anything fails, it is a **regression** — file it with the actual response.
> Companion files: `mentoring_qa_report_2026-08-06-green.md` (results) · `mentoring_qa_e2e.sh` / `mentoring_qa_flow5.sh` (automated suites).

---

## 0. Preconditions (do this first)

```bash
# 1. Postgres up (Docker)
docker ps | grep jagoai_postgres          # 0.0.0.0:5434->5432
# 2. API server up on :3005 (restart it to reset the in-memory rate bucket)
cd "D:\1. ASET JAGOAI\2. VIBE CODED\jagoaischool"
netstat -ano | grep ':3005' | grep LISTEN  # find PID
taskkill //F //PID <PID>
nohup npx tsx server/index.ts > /tmp/jagoai-api.log 2>&1 &
sleep 14 && curl -s -o /dev/null -w '%{http_code}\n' http://localhost:3005/api/mentors   # expect 401 (auth-required) = healthy
# 3. Reset login/booking rate limits (DB-backed)
docker exec jagoai_postgres psql -U jagoai -d jago_ai_school -c "DELETE FROM rate_limits"
```

**Accounts**

| Role | Email / Password | Notes |
|:--|:--|:--|
| Learner | `budi.s@email.com` / `password123` | id 1 |
| Tentor | `mentor.andi@jagoai.com` / `password123` | name "Mentor Andi", id tentor1 |
| Admin | `alex@jagoai.com` / `jagoai_dev_admin_2026` | id 6 |

**Cookie setup (used by all curl examples below)**

```bash
API=http://localhost:3005/api
curl -s -m 8 -c /tmp/qa_l.txt -H 'Content-Type: application/json' -d '{"email":"budi.s@email.com","password":"password123"}' $API/auth/login > /dev/null
curl -s -m 8 -c /tmp/qa_t.txt -H 'Content-Type: application/json' -d '{"email":"mentor.andi@jagoai.com","password":"password123"}' $API/auth/login > /dev/null
curl -s -m 8 -c /tmp/qa_a.txt -H 'Content-Type: application/json' -d '{"email":"alex@jagoai.com","password":"jagoai_dev_admin_2026"}' $API/auth/login > /dev/null
```

---

## Part A — Automated Baseline (fast, run first)

```bash
cd "D:\1. ASET JAGOAI\10. AGENT\FREEBUFF"
bash mentoring_qa_e2e.sh      # expect: PASS=54 FAIL=0
bash mentoring_qa_flow5.sh    # expect: PASS=5  FAIL=0
```
If `429` appears: `DELETE FROM rate_limits` and re-run. Both suites are idempotent (self-cleaning).

---

## Part B — Manual API Test Cases

> Booking window rule: **today .. today+14 days only**. Compute dates with
> `D2=$(date -d "+2 days" +%F)`, `D3=$(date -d "+3 days" +%F)`, etc.

### TC-01 Catalog — `GET /api/mentors` (auth required)
```bash
curl -s -m 8 -b /tmp/qa_l.txt $API/mentors
```
- **Expect:** `200`; array with `Mentor Andi`; each item has keys `id, name, avatar, bio, expertise, rating, reviewCount, totalSessions, nextAvailableSlot, sessionFee`.
- No cookie → **401**.

### TC-02 Tentor sets availability — `PUT /api/tentor/availability` (bulk replace)
```bash
curl -s -m 8 -b /tmp/qa_t.txt -X PUT $API/tentor/availability -H 'Content-Type: application/json' \
  -d '{"days":["senin","rabu"],"slots":["09:00-10:00"],"duration":60,"sessionFee":150000,"autoAccept":false}'
```
- **Expect:** `200` `{"success":true,"slots":[...]}`; `GET /api/tentor/slots` shows `09:00:00`; fee `150000`.

### TC-03 Mentor calendar (learner view) — `GET /api/mentors/:id/calendar?month=YYYY-MM`
```bash
curl -s -m 8 -b /tmp/qa_l.txt "$API/mentors/tentor1/calendar?month=$(date +%Y-%m)"
```
- **Expect:** `200` `{slots:[], bookedDates:[], blockedDates:[], month:"YYYY-MM"}`.

### TC-04 Blocked days CRUD (tentor)
```bash
# create (whole-day block)
curl -s -m 8 -b /tmp/qa_t.txt -X POST $API/tentor/blocked-days -H 'Content-Type: application/json' \
  -d "{\"blockDate\":\"$D2\",\"reason\":\"QA test block\"}"
# per-hour block:
#   -d "{\"blockDate\":\"$D2\",\"blockStart\":\"07:00\",\"blockEnd\":\"08:00\",\"reason\":\"...\"}"
# list
curl -s -m 8 -b /tmp/qa_t.txt $API/tentor/blocked-days
# delete
curl -s -m 8 -b /tmp/qa_t.txt -X DELETE $API/tentor/blocked-days/<id>
```
- **Expect:** create **201** (response includes `id, blockDate, blockStart, blockEnd, reason, conflictingBookings`); list **200**; delete **200** `{"success":true}`.

### TC-05 Booking happy path — `POST /api/consultations`
```bash
BOOK=$(curl -s -m 8 -b /tmp/qa_l.txt -X POST $API/consultations -H 'Content-Type: application/json' \
  -d "{\"type\":\"MENTORSHIP\",\"targetName\":\"Mentor Andi\",\"topic\":\"TC-05\",\"details\":\"x\",\"sessionDate\":\"$D2\",\"sessionTime\":\"09:00 - 10:00 WIB\"}")
CID=$(echo "$BOOK" | grep -oE '"id":"[^"]+"' | head -1 | cut -d'"' -f4)
echo "$BOOK"   # expect {"success":true,"id":"cons_..."}
```
- **Expect:** **201**; NO `transactions` row created yet (pay-after-approval — verify: `SELECT count(*) FROM transactions WHERE referenceid='cons_...'` = 0).

### TC-06 Booking window enforcement
```bash
curl -s -m 8 -b /tmp/qa_l.txt -X POST $API/consultations -H 'Content-Type: application/json' \
  -d '{"type":"MENTORSHIP","targetName":"Mentor Andi","topic":"TC-06a","details":"","sessionDate":"2020-01-01","sessionTime":"09:00 - 10:00 WIB"}' -o /dev/null -w '%{http_code}'
#  +15 days:  D15=$(date -d "+15 days" +%F)
```
- **Expect:** past date → **400** "sudah lewat"; +15d → **400** "2 minggu ke depan".

### TC-07 Slot conflict
Re-book the exact TC-05 slot → **409** `"Slot sudah dipesan..."`. (Also covers re-booking a COMPLETED slot → **409**.)

### TC-08 Blocked-time booking rejected
- Tentor blocks `$D3 10:00-12:00`, then learner books `$D3 11:00-12:00` → **409** `BLOCKED_TIME:...`.
- Learner books `$D3 13:00-14:00` (outside block) → **201**.

### TC-09 Approve + auto meeting link — `PUT /api/consultations/:id/status`
```bash
curl -s -m 8 -b /tmp/qa_t.txt -X PUT $API/consultations/$CID/status -H 'Content-Type: application/json' -d '{"status":"APPROVED"}'
```
- **Expect:** **200**; `status:"APPROVED"`; `meetingLink` auto-generated (`https://meet.google.com/...`).

### TC-10 Edit meeting link — `PUT /api/tentor/consultations/:id/meeting-link`
- **Expect:** **200** `{"success":true,"meetingLink":"..."}`.

### TC-11 Complete — status COMPLETED
- **Expect:** **200**; a learner notification + rating reminder are created.

### TC-12 Rating — `PUT /api/consultations/:id/rating`
```bash
curl -s -m 8 -b /tmp/qa_l.txt -X PUT $API/consultations/$CID/rating -H 'Content-Type: application/json' -d '{"stars":5,"feedback":"great"}'
curl -s -m 8 -b /tmp/qa_l.txt -X PUT $API/consultations/$CID/rating -H 'Content-Type: application/json' -d '{"stars":4}' -o /dev/null -w '%{http_code}'
```
- **Expect:** first **200**; second **409** "Sesi ini sudah dirating." (double-rating guard).
- Rating a non-COMPLETED session → **409**.

### TC-13 Decline — with and without reason
```bash
curl -s -m 8 -b /tmp/qa_t.txt -X PUT $API/consultations/$CID/status -H 'Content-Type: application/json' -d '{"status":"DECLINED","reason":"Jadwal bentrok"}'
docker exec jagoai_postgres psql -U jagoai -d jago_ai_school -t -c "SELECT cancelreason FROM consultations WHERE id='$CID'"
```
- **Expect:** **200** `DECLINED`; reason stored; without reason → default `"Ditolak oleh tentor"`.

### TC-14 Learner cancel + 80% refund — `PUT /api/consultations/:id/cancel`
```bash
curl -s -m 8 -b /tmp/qa_l.txt -X PUT $API/consultations/$CID/cancel -H 'Content-Type: application/json' -d '{"reason":"Mendadak"}'
docker exec jagoai_postgres psql -U jagoai -d jago_ai_school -t -c "SELECT status, cancelledby FROM consultations WHERE id='$CID'"
docker exec jagoai_postgres psql -U jagoai -d jago_ai_school -t -c "SELECT category, grossamount, status FROM transactions WHERE referenceid='$CID'"
```
- **Expect:** `CANCELLED | LEARNER`; refund row `REFUND | 120000 | COMPLETED` (80% of 150000); **re-cancel → 409**; "Sesi Dibatalkan" + "Refund Diproses" notifications.

### TC-15 Pay-after-approval — `PUT /api/consultations/:id/pay`
```bash
curl -s -m 8 -b /tmp/qa_l.txt -X PUT $API/consultations/$CID/pay -H 'Content-Type: application/json' -d '{}'
curl -s -m 8 -b /tmp/qa_l.txt -X PUT $API/consultations/$CID/pay -H 'Content-Type: application/json' -d '{}' -o /dev/null -w '%{http_code}'
```
- **Expect:** first **200** `{"success":true,"orderId":"#ORD-...","transactionId":"trx_..."}`; second **409** "Sesi ini sudah dibayar."; transaction row `CONSULTATION | 150000 | COMPLETED`, `mentorshare=120000`.
- Pay before APPROVED → **409**; pay a session with price 0 → **400**.

### TC-16 RBAC negatives
| Call | Expect |
|:--|:--|
| learner `PUT /api/consultations/:id/status` | **403** |
| learner `GET /api/admin/pending-mentors` | **403** |
| learner `GET /api/tentor/earnings` | **403** |
| no-auth `POST /api/consultations` | **401** |
| learner `GET /api/users/<other>/consultations` | **403** |
| no-auth `GET /api/users/1/consultations` | **401** |

### TC-17 Mentor application → approve / reject (FLOW5)
```bash
# seed a fresh applicant (full bcrypt hash of 'password123', NO backslashes)
HASH='$2b$10$63PcJNueBXiKSKKOOnamB.u/2peYkPAjnDjhvCl12d6QkO6WUAiam'
docker exec jagoai_postgres psql -U jagoai -d jago_ai_school -c "DELETE FROM users WHERE id='qa_m1'" 
docker exec jagoai_postgres psql -U jagoai -d jago_ai_school -c "INSERT INTO users (id,name,email,role,password,status) VALUES ('qa_m1','QA One','qa_m1@test.local','learner','$HASH','active')"
curl -s -m 8 -c /tmp/qa_m1.txt -H 'Content-Type: application/json' -d '{"email":"qa_m1@test.local","password":"password123"}' $API/auth/login > /dev/null
curl -s -m 8 -b /tmp/qa_m1.txt -X POST $API/mentors/register -H 'Content-Type: application/json' -d '{"bio":"QA","expertise":["AI"],"cvUrl":"https://cv.test/x.pdf"}' -o /dev/null -w '%{http_code}'
curl -s -m 8 -b /tmp/qa_a.txt -X PUT $API/admin/mentors/qa_m1/approve -H 'Content-Type: application/json' -d '{"action":"APPROVE"}'
docker exec jagoai_postgres psql -U jagoai -d jago_ai_school -t -c "SELECT role||'|'||status FROM users WHERE id='qa_m1'"
```
- **Expect:** register **200** (re-register while PENDING_MENTOR → **409**); approve **200** → `tentor|Aktif`; reject action → **200**.
- `GET /api/admin/pending-mentors` → **200** with `cvUrl`, `internalNotes`, `registerDate`.

### TC-18 Auto-expire (FLOW4)
```bash
docker exec jagoai_postgres psql -U jagoai -d jago_ai_school -c "DELETE FROM consultations WHERE id IN ('qa_exp1','qa_exp2')"
docker exec jagoai_postgres psql -U jagoai -d jago_ai_school -c "INSERT INTO consultations (id,userid,type,targetname,topic,status,createdat) VALUES ('qa_exp1','1','MENTORSHIP','Mentor Andi','QA Exp','SCHEDULED',NOW()-INTERVAL '4 days')"
curl -s -m 8 -b /tmp/qa_t.txt $API/tentor/consultations > /dev/null   # GET triggers auto-expire
docker exec jagoai_postgres psql -U jagoai -d jago_ai_school -t -c "SELECT status, cancelreason FROM consultations WHERE id='qa_exp1'"
```
- **Expect:** `CANCELLED | Kedaluwarsa: tidak disetujui dalam 3 hari`; APPROVED with past `sessionDate` → auto-cancel too.

### TC-19 Notifications
```bash
curl -s -m 8 -b /tmp/qa_l.txt $API/notifications
```
- **Expect:** **200** array with keys `id,title,message,isRead,time,timestamp,userId,type,payload`. After a full flow, learner should see: Permintaan Sesi Terkirim, Update Sesi Mentoring (+link), Beri Rating Sesi ⭐, Terima Kasih! 🙏, Refund Diproses; tentor: Permintaan Mentoring Baru, Meeting Link Dibuat, Rating Baru! ⭐, Sesi Dibatalkan, Pembayaran Diterima.

---

## Part C — UI Test Cases (browser, manual)

### Learner
| # | Check | Expect |
|:--|:--|:--|
| UI-1 | Catalog `/learner/mentoring` | Mentor cards with picture, name, title, bio, speciality tags, fee; search box + specialty filter pills (All / Generative AI / Computer Vision / per-tag) work |
| UI-2 | Mentor detail | Bigger layout (profile + calendar left, booking form right); no cramped card |
| UI-3 | Booking date input | `min` = today, `max` = today+14; past dates not selectable |
| UI-4 | Blocked slots | Calendar shows blocked hours red; booking a blocked time → "Waktu Tidak Terjangkau" error, no request sent |
| UI-5 | Topic dropdown | Has **"Other (tulis sendiri)"** option → free-text input appears and is required |
| UI-6 | Submit booking | Goes to **Booking Success** ("Menunggu Konfirmasi Tentor"), NOT payment — no QR at this step |
| UI-7 | After tentor approves | Learner gets notification; unpaid APPROVED session appears on mentoring page with **Bayar** (QR payment screen) → confirm → session paid |
| UI-8 | Completed slots | Mentor's finished session slots stay blocked/unavailable for new bookings |

### Tentor
| # | Check | Expect |
|:--|:--|:--|
| UI-9 | "Atur ketersediaan slot" button | Navigates to **Kalender** tab (not blank, not modal-only) |
| UI-10 | Calendar | Shows only current + next week (2 weeks); prev/next arrows disabled at the ends |
| UI-11 | Block a slot | Click empty cell → inline form with reason; save → red cell with reason; click red cell → edit/delete |
| UI-12 | Honor card | "Honor Terkumpul" updates in real time after learner pays (uses `GET /api/tentor/earnings`) |
| UI-13 | Schedule badges | DECLINED/CANCELLED show correct badges (not COMPLETED); decline has a reason modal |

---

## Part D — Cleanup & Reporting

```bash
docker exec jagoai_postgres psql -U jagoai -d jago_ai_school -c "DELETE FROM consultations WHERE topic LIKE 'QA E2E%' OR id IN ('qa_exp1','qa_exp2'); DELETE FROM users WHERE id IN ('qa_m1'); DELETE FROM transactions WHERE id LIKE 'refund_%' OR referenceid LIKE '#ORD-cons%'; DELETE FROM notifications WHERE message LIKE '%QA E2E%'; DELETE FROM rate_limits;"
```

**Report format (reply to the requester):**
```
SUITE: e2e PASS=54/FAIL=0 · flow5 PASS=5/FAIL=0
TC-01..TC-19: PASS/FAIL per case (list the failing ones with actual response)
UI-1..UI-13: PASS/FAIL per case
DB baseline: clean = yes/no
```

---

## Known Gotchas
1. **Login is DB-backed rate-limited** — too many logins → 429 → empty cookie jars → mysterious 401s. Fix: `DELETE FROM rate_limits`.
2. **Booking rate limit** 10/15min per ip+user — restart the server to reset, or clear `rate_limits`.
3. **`?` placeholder in psql `-t` output is space-padded** — grep `CANCELLED | LEARNER` with `grep -qE 'CANCELLED *\| *LEARNER'`.
4. **Postgres lowercases unquoted identifiers** — camelCase in code is mapped by `columnCase.generated.ts` (run `npm run gen:column-case` after adding columns; restart server after regenerating).
5. **Restart the API server after any server-route edit** (module cache).

*Generated by Buffy on 2026-08-06 — all expected values verified live against `jagoai_postgres`.*
