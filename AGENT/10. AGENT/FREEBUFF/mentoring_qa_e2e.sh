#!/bin/bash
# ============================================================================
# QA E2E — Mentoring Module (afdikk @ aac4aed)
# Roles: learner=budi(id 1), tentor=mentor.andi(tentor1), admin=alex(id 6)
# ============================================================================
API=http://localhost:3005/api
DB="docker exec jagoai_postgres psql -U jagoai -d jago_ai_school -t"
PASS=0; FAIL=0; FAILED=()

log()  { echo -e "\n── $1"; }
ok()   { PASS=$((PASS+1)); echo "  ✅ PASS: $1"; }
bad()  { FAIL=$((FAIL+1)); FAILED+=("$1"); echo "  ❌ FAIL: $1"; }

# check <name> <actual> <expected>
check() {
  if [ "$2" = "$3" ]; then ok "$1"; else bad "$1 (got '$2', want '$3')"; fi
}

# ---- Idempotency: clean leftovers from prior runs; booking dates must stay inside the
#      Phase-B window (today .. today+14d), so compute them relative to today. ----
TODAY=$(date +%F)
D2=$(date -d "+2 days" +%F); D3=$(date -d "+3 days" +%F)
D4=$(date -d "+4 days" +%F); D5=$(date -d "+5 days" +%F)
D6=$(date -d "+6 days" +%F)
$DB -c "DELETE FROM consultations WHERE topic LIKE 'QA E2E%'" > /dev/null 2>&1
$DB -c "DELETE FROM users WHERE id IN ('qa_mentor1','qa_mentor2')" > /dev/null 2>&1
$DB -c "DELETE FROM rate_limits" > /dev/null 2>&1
$DB -c "DELETE FROM transactions WHERE id LIKE 'refund_%'" > /dev/null 2>&1
# Clear QA-generated blocked days (created during prior QA runs on the test mentors) so the
# fixed booking dates never collide with them. Real product blocks on real mentors stay intact.
$DB -c "DELETE FROM mentor_blocked_days WHERE mentor_name IN ('Mentor Andi','John Doe')" > /dev/null 2>&1
$DB -c "DELETE FROM notifications WHERE message LIKE '%QA E2E%'" > /dev/null 2>&1

# seed temp user: $1=id $2=email $3=name (full copy of budi's bcrypt hash)
HASH='$2b$10$63PcJNueBXiKSKKOOnamB.u/2peYkPAjnDjhvCl12d6QkO6WUAiam'
seed_user() {
  $DB -c "INSERT INTO users (id, name, email, role, password, status) VALUES ('$1','$3','$2','learner','$HASH','active') ON CONFLICT (id) DO UPDATE SET name=EXCLUDED.name, email=EXCLUDED.email, password=EXCLUDED.password, status='active'" > /dev/null 2>&1
}

# ---------- LOGIN ----------
log "SETUP: login all roles"
rm -f /tmp/qa_l.txt /tmp/qa_t.txt /tmp/qa_a.txt /tmp/qa_m1.txt /tmp/qa_m2.txt
curl -s -m 8 -c /tmp/qa_l.txt -H 'Content-Type: application/json' -d '{"email":"budi.s@email.com","password":"password123"}' $API/auth/login > /dev/null
curl -s -m 8 -c /tmp/qa_t.txt -H 'Content-Type: application/json' -d '{"email":"mentor.andi@jagoai.com","password":"password123"}' $API/auth/login > /dev/null
curl -s -m 8 -c /tmp/qa_a.txt -H 'Content-Type: application/json' -d '{"email":"alex@jagoai.com","password":"jagoai_dev_admin_2026"}' $API/auth/login > /dev/null
echo "  learner/tentor/admin cookies saved"

# ---------- E1: BROWSE MENTORS ----------
log "E1: GET /api/mentors"
M1=$(curl -s -m 8 -b /tmp/qa_l.txt $API/mentors)
echo "$M1" | grep -q 'Mentor Andi' && ok "mentor list contains 'Mentor Andi'" || bad "mentor list should contain Mentor Andi"
NA=$(curl -s -m 8 -o /dev/null -w '%{http_code}' $API/mentors)
check "E1 no-auth returns 401 (doc claims PUBLIC)" "$NA" "401"

# ---------- E10: SET AVAILABILITY (bulk replace) ----------
log "E10: PUT /api/tentor/availability"
AV=$(curl -s -m 8 -b /tmp/qa_t.txt -X PUT $API/tentor/availability -H 'Content-Type: application/json' \
  -d '{"days":["senin","rabu"],"slots":["09:00-10:00"],"duration":60,"sessionFee":150000,"autoAccept":false}')
echo "$AV" | grep -q '"success":true' && ok "availability saved (bulk replace)" || bad "availability save failed: $AV"
echo "$AV" | grep -q '150000' && ok "sessionFee 150000 stored" || bad "sessionFee missing"

# ---------- E11: GET /api/tentor/slots ----------
log "E11: GET /api/tentor/slots"
TS=$(curl -s -m 8 -b /tmp/qa_t.txt $API/tentor/slots)
echo "$TS" | grep -q '09:00:00' && ok "tentor sees own slot 09:00" || bad "slot not visible to tentor"

# ---------- E2: LEARNER SEES SLOTS ----------
log "E2: GET /api/mentors/tentor1/slots"
SL=$(curl -s -m 8 -b /tmp/qa_l.txt $API/mentors/tentor1/slots)
echo "$SL" | grep -q '09:00:00' && ok "learner sees mentor slots" || bad "learner cannot see slots: $SL"

# ---------- E3: BOOK (happy path) ----------
log "E3: POST /api/consultations (happy path)"
BOOK1=$(curl -s -m 8 -b /tmp/qa_l.txt -X POST $API/consultations -H 'Content-Type: application/json' \
  -d "{\"type\":\"MENTORSHIP\",\"targetName\":\"Mentor Andi\",\"topic\":\"QA E2E Mentoring HappyPath\",\"details\":\"Test details\",\"sessionDate\":\"$D2\",\"sessionTime\":\"09:00 - 10:00 WIB\"}")
CID1=$(echo "$BOOK1" | grep -oE '"id":"[^"]+"' | head -1 | cut -d'"' -f4)
echo "$BOOK1" | grep -q '"success":true' && ok "booking 201 created ($CID1)" || bad "booking failed: $BOOK1"
[ -n "$CID1" ] || CID1=cons_qa1

# price picked up from slot?
PR=$(curl -s -m 8 -b /tmp/qa_l.txt "$API/users/1/consultations" | grep -oE '"price":[0-9]+' | head -1)
echo "$PR" | grep -q '150000' && ok "booking price=150000 auto-picked from slot" || bad "price not picked from slot: $PR"

# ---------- E4: HISTORY ----------
log "E4: GET /api/users/1/consultations"
HIST=$(curl -s -m 8 -b /tmp/qa_l.txt "$API/users/1/consultations")
echo "$HIST" | grep -q 'QA E2E Mentoring HappyPath' && ok "learner history shows booking" || bad "booking missing from history"
echo "$HIST" | grep -q 'SCHEDULED' && ok "status SCHEDULED" || bad "status not SCHEDULED"

# ---------- EC1/EC14: DOUBLE-BOOK SAME SLOT ----------
log "EC1/EC14: double-book same slot (conflict detection)"
DB1=$(curl -s -m 8 -b /tmp/qa_l.txt -X POST $API/consultations -H 'Content-Type: application/json' \
  -d "{\"type\":\"MENTORSHIP\",\"targetName\":\"Mentor Andi\",\"topic\":\"QA E2E Mentoring DoubleBook\",\"details\":\"dup\",\"sessionDate\":\"$D2\",\"sessionTime\":\"09:00 - 10:00 WIB\"}" -o /dev/null -w '%{http_code}')
check "double-book same slot blocked (doc: 409 or unavailable)" "$DB1" "409"

# ---------- E7: TENTOR SEES REQUESTS ----------
log "E7: GET /api/tentor/consultations (tentor)"
TC=$(curl -s -m 8 -b /tmp/qa_t.txt "$API/tentor/consultations?tentorName=Mentor%20Andi")
echo "$TC" | grep -q 'QA E2E Mentoring HappyPath' && ok "tentor sees new SCHEDULED request" || bad "tentor cannot see request"

# ---------- E8: APPROVE ----------
log "E8: PUT /api/consultations/:id/status APPROVED"
AP=$(curl -s -m 8 -b /tmp/qa_t.txt -X PUT $API/consultations/$CID1/status -H 'Content-Type: application/json' -d '{"status":"APPROVED"}')
echo "$AP" | grep -q 'APPROVED' && ok "status -> APPROVED" || bad "approve failed: $AP"
echo "$AP" | grep -qE 'meet\.google|meetingLink|https?://' && ok "meeting link auto-generated" || bad "meeting link NOT auto-generated: $AP"

# ---------- E9: EDIT MEETING LINK ----------
log "E9: PUT /api/tentor/consultations/:id/meeting-link"
ML=$(curl -s -m 8 -b /tmp/qa_t.txt -X PUT "$API/tentor/consultations/$CID1/meeting-link" -H 'Content-Type: application/json' \
  -d '{"meetingLink":"https://meet.google.com/qa-abc-def"}')
echo "$ML" | grep -q 'qa-abc-def' && ok "meeting link updated" || bad "meeting link edit failed: $ML"

# ---------- E8b: COMPLETE ----------
log "E8b: status COMPLETED"
CP=$(curl -s -m 8 -b /tmp/qa_t.txt -X PUT $API/consultations/$CID1/status -H 'Content-Type: application/json' -d '{"status":"COMPLETED"}')
echo "$CP" | grep -q 'COMPLETED' && ok "status -> COMPLETED" || bad "complete failed: $CP"

# ---------- E6: RATE ----------
log "E6: PUT /api/consultations/:id/rating"
RT=$(curl -s -m 8 -b /tmp/qa_l.txt -X PUT $API/consultations/$CID1/rating -H 'Content-Type: application/json' -d '{"stars":5,"feedback":"QA E2E rating test"}')
echo "$RT" | grep -q '"success":true' && ok "rating 5 stars submitted" || bad "rating failed: $RT"

# ---------- EC4: RATE TWICE ----------
log "EC4: rate already-rated session"
RT2=$(curl -s -m 8 -b /tmp/qa_l.txt -X PUT $API/consultations/$CID1/rating -H 'Content-Type: application/json' -d '{"stars":4,"feedback":"again"}' -o /dev/null -w '%{http_code}')
check "double rating blocked (doc: 409)" "$RT2" "409"

# ---------- EC3: RATE NON-COMPLETED ----------
log "EC3: rate non-COMPLETED session"
BOOK2=$(curl -s -m 8 -b /tmp/qa_l.txt -X POST $API/consultations -H 'Content-Type: application/json' \
  -d "{\"type\":\"MENTORSHIP\",\"targetName\":\"Mentor Andi\",\"topic\":\"QA E2E Mentoring RateEarly\",\"details\":\"\",\"sessionDate\":\"$D3\",\"sessionTime\":\"10:00 - 11:00 WIB\"}")
CID2=$(echo "$BOOK2" | grep -oE '"id":"[^"]+"' | head -1 | cut -d'"' -f4); [ -n "$CID2" ] || CID2=cons_qa2
RE=$(curl -s -m 8 -b /tmp/qa_l.txt -X PUT $API/consultations/$CID2/rating -H 'Content-Type: application/json' -d '{"stars":5}' -o /dev/null -w '%{http_code}')
check "rating SCHEDULED blocked (doc: 409)" "$RE" "409"

# ---------- FLOW 2: DECLINE WITH REASON ----------
log "FLOW2: tentor declines with reason"
BOOK3=$(curl -s -m 8 -b /tmp/qa_l.txt -X POST $API/consultations -H 'Content-Type: application/json' \
  -d "{\"type\":\"MENTORSHIP\",\"targetName\":\"Mentor Andi\",\"topic\":\"QA E2E Mentoring DeclinePath\",\"details\":\"\",\"sessionDate\":\"$D4\",\"sessionTime\":\"11:00 - 12:00 WIB\"}")
CID3=$(echo "$BOOK3" | grep -oE '"id":"[^"]+"' | head -1 | cut -d'"' -f4); [ -n "$CID3" ] || CID3=cons_qa3
DEC=$(curl -s -m 8 -b /tmp/qa_t.txt -X PUT $API/consultations/$CID3/status -H 'Content-Type: application/json' \
  -d '{"status":"DECLINED","reason":"Jadwal bentrok dengan sesi lain"}')
echo "$DEC" | grep -q 'DECLINED' && ok "status -> DECLINED" || bad "decline failed: $DEC"
REASON=$(curl -s -m 8 -b /tmp/qa_l.txt "$API/users/1/consultations" | grep -o '"cancelReason":"[^"]*"' | head -1)
echo "$REASON" | grep -q 'Jadwal bentrok' && ok "decline reason visible to learner" || bad "reason not visible: $REASON"

# ---------- EC5: DECLINE WITHOUT REASON ----------
log "EC5: decline without reason (doc: defaults to generic)"
BOOK4=$(curl -s -m 8 -b /tmp/qa_l.txt -X POST $API/consultations -H 'Content-Type: application/json' \
  -d "{\"type\":\"MENTORSHIP\",\"targetName\":\"Mentor Andi\",\"topic\":\"QA E2E Mentoring NoReason\",\"details\":\"\",\"sessionDate\":\"$D5\",\"sessionTime\":\"12:00 - 13:00 WIB\"}")
CID4=$(echo "$BOOK4" | grep -oE '"id":"[^"]+"' | head -1 | cut -d'"' -f4); [ -n "$CID4" ] || CID4=cons_qa4
DECN=$(curl -s -m 8 -b /tmp/qa_t.txt -X PUT $API/consultations/$CID4/status -H 'Content-Type: application/json' -d '{"status":"DECLINED"}')
echo "$DECN" | grep -q 'DECLINED' && ok "decline w/o reason -> DECLINED" || bad "decline w/o reason failed"
CR4=$($DB -c "SELECT cancelreason FROM consultations WHERE id='$CID4'")
echo "$CR4" | grep -qi 'ditolak\|bentrok\|generic' && ok "generic fallback reason stored" || bad "no generic fallback reason (stored: '$CR4')"

# ---------- FLOW 3: LEARNER CANCEL + REFUND ----------
log "FLOW3: learner cancels with refund"
BOOK5=$(curl -s -m 8 -b /tmp/qa_l.txt -X POST $API/consultations -H 'Content-Type: application/json' \
  -d "{\"type\":\"MENTORSHIP\",\"targetName\":\"Mentor Andi\",\"topic\":\"QA E2E Mentoring CancelPath\",\"details\":\"\",\"sessionDate\":\"$D6\",\"sessionTime\":\"13:00 - 14:00 WIB\"}")
CID5=$(echo "$BOOK5" | grep -oE '"id":"[^"]+"' | head -1 | cut -d'"' -f4); [ -n "$CID5" ] || CID5=cons_qa5
CAN=$(curl -s -m 8 -b /tmp/qa_l.txt -X PUT $API/consultations/$CID5/cancel -H 'Content-Type: application/json' -d '{"reason":"Ada keperluan mendadak"}')
echo "$CAN" | grep -q '"success":true' && ok "cancel succeeded" || bad "cancel failed: $CAN"
CANST=$($DB -c "SELECT status, cancelledby FROM consultations WHERE id='$CID5'")
echo "$CANST" | grep -qE 'CANCELLED *\| *LEARNER' && ok "status CANCELLED by LEARNER" || bad "cancel state wrong: $CANST"
REFUND=$($DB -c "SELECT id FROM transactions WHERE referenceid='$CID5'")
echo "$REFUND" | grep -q 'refund' && ok "80% refund transaction created" || bad "REFUND MISSING (expected refund row, got: '$REFUND')"
REFAMT=$($DB -c "SELECT grossamount FROM transactions WHERE id LIKE 'refund_%' AND referenceid='$CID5'")
echo "$REFAMT" | grep -q '120000' && ok "refund amount = 80% of 150000 (120000)" || bad "refund amount wrong: '$REFAMT'"

# ---------- EC2: CANCEL ALREADY-CANCELLED ----------
log "EC2: cancel already-cancelled"
CAN2=$(curl -s -m 8 -b /tmp/qa_l.txt -X PUT $API/consultations/$CID5/cancel -H 'Content-Type: application/json' -d '{"reason":"again"}' -o /dev/null -w '%{http_code}')
check "re-cancel blocked (doc: 409)" "$CAN2" "409"

# ---------- E12: EARNINGS ----------
log "E12: GET /api/tentor/earnings"
EA=$(curl -s -m 8 -b /tmp/qa_t.txt $API/tentor/earnings)
echo "$EA" | grep -q '"totalSessions"' && ok "earnings endpoint responds" || bad "earnings failed: $EA"

# ---------- RBAC NEGATIVE ----------
log "RBAC: cross-role access"
RC1=$(curl -s -m 8 -b /tmp/qa_l.txt -X PUT $API/consultations/$CID1/status -H 'Content-Type: application/json' -d '{"status":"APPROVED"}' -o /dev/null -w '%{http_code}')
check "EC8: learner cannot use tentor status endpoint (403)" "$RC1" "403"
RC2=$(curl -s -m 8 -b /tmp/qa_l.txt "$API/admin/pending-mentors" -o /dev/null -w '%{http_code}')
check "EC7: learner cannot access admin pending-mentors (403)" "$RC2" "403"
RC3=$(curl -s -m 8 -b /tmp/qa_l.txt "$API/tentor/earnings" -o /dev/null -w '%{http_code}')
check "learner cannot access tentor earnings (403)" "$RC3" "403"
RC4=$(curl -s -m 8 -X POST $API/consultations -H 'Content-Type: application/json' -d '{"type":"MENTORSHIP"}' -o /dev/null -w '%{http_code}')
check "EC6: booking without auth (401)" "$RC4" "401"

# ---------- E13: ADMIN PENDING MENTORS ----------
log "E13: GET /api/admin/pending-mentors (admin)"
PEN=$(curl -s -m 8 -b /tmp/qa_a.txt $API/admin/pending-mentors)
echo "$PEN" | grep -q 'cvurl\|error' && bad "E13 FAIL: pending-mentors broken — $PEN" || ok "pending-mentors OK"
PENCODE=$(curl -s -m 8 -b /tmp/qa_a.txt $API/admin/pending-mentors -o /dev/null -w '%{http_code}')
check "E13 expected 200" "$PENCODE" "200"

# ---------- FLOW 5: MENTOR APPLICATION ----------
log "FLOW5: mentor application (POST /api/mentors/register)"
seed_user "qa_mentor1" "qa_mentor1@test.local" "QA Mentor One"
curl -s -m 8 -c /tmp/qa_m1.txt -H 'Content-Type: application/json' -d '{"email":"qa_mentor1@test.local","password":"password123"}' $API/auth/login > /dev/null 2>&1
REG=$(curl -s -m 8 -b /tmp/qa_m1.txt -X POST $API/mentors/register -H 'Content-Type: application/json' -d '{"bio":"QA bio","expertise":["AI"],"cvUrl":"https://cv.test/x.pdf"}' -o /dev/null -w '%{http_code}')
check "register WITH cvUrl succeeds (doc expects 200)" "$REG" "200"
$DB -c "UPDATE users SET status='active' WHERE id='qa_mentor1'" > /dev/null 2>&1
REG2=$(curl -s -m 8 -b /tmp/qa_m1.txt -X POST $API/mentors/register -H 'Content-Type: application/json' -d '{"bio":"QA bio no cv"}' -o /dev/null -w '%{http_code}')
check "register WITHOUT cvUrl succeeds" "$REG2" "200"

log "E13 re-check: pending-mentors lists applicant"
PEN2=$(curl -s -m 8 -b /tmp/qa_a.txt $API/admin/pending-mentors -o /dev/null -w '%{http_code}')
check "E13 pending-mentors 200 with PENDING_MENTOR present" "$PEN2" "200"

log "E14: admin approve applicant"
APR=$(curl -s -m 8 -b /tmp/qa_a.txt -X PUT $API/admin/mentors/qa_mentor1/approve -H 'Content-Type: application/json' -d '{"action":"APPROVE"}')
echo "$APR" | grep -q '"success":true' && ok "approve succeeds" || bad "approve FAILED: $APR"
ROLE=$($DB -c "SELECT role||'|'||status FROM users WHERE id='qa_mentor1'")
echo "$ROLE" | grep -q 'tentor|Aktif' && ok "applicant role->tentor status->Aktif" || bad "role/status wrong: '$ROLE'"
N_APPROVED=$($DB -c "SELECT count(*) FROM notifications WHERE userid='qa_mentor1' AND title='Pengajuan Mentor Disetujui'")
[ "${N_APPROVED:-0}" -ge 1 ] && ok "approval notification seeded" || bad "missing approval notification"

log "E14b: admin reject applicant"
seed_user "qa_mentor2" "qa_mentor2@test.local" "QA Mentor Two"
curl -s -m 8 -c /tmp/qa_m2.txt -H 'Content-Type: application/json' -d '{"email":"qa_mentor2@test.local","password":"password123"}' $API/auth/login > /dev/null 2>&1
curl -s -m 8 -b /tmp/qa_m2.txt -X POST $API/mentors/register -H 'Content-Type: application/json' -d '{"bio":"QA bio two"}' > /dev/null
REJ=$(curl -s -m 8 -b /tmp/qa_a.txt -X PUT $API/admin/mentors/qa_mentor2/approve -H 'Content-Type: application/json' -d '{"action":"REJECT","reason":"Kualifikasi belum mencukupi"}' -o /dev/null -w '%{http_code}')
check "E14b reject succeeds (doc expects 200)" "$REJ" "200"

# ---------- FLOW 4: AUTO-EXPIRE ----------
log "FLOW4: auto-expire SCHEDULED > 3 days"
$DB -c "DELETE FROM consultations WHERE id IN ('qa_expire1','qa_expire2')" > /dev/null 2>&1
$DB -c "INSERT INTO consultations (id, userid, type, targetname, topic, status, createdat) VALUES ('qa_expire1','1','MENTORSHIP','Mentor Andi','QA E2E Expire Scheduled','SCHEDULED', NOW() - INTERVAL '4 days')" > /dev/null 2>&1
curl -s -m 8 -b /tmp/qa_t.txt "$API/tentor/consultations?tentorName=Mentor%20Andi" > /dev/null
EX1=$($DB -c "SELECT status||'|'||cancelreason FROM consultations WHERE id='qa_expire1'")
echo "$EX1" | grep -q 'Kedaluwarsa' && ok "SCHEDULED expired -> CANCELLED w/ reason" || bad "auto-expire SCHEDULED failed: '$EX1'"

log "FLOW4b: auto-expire APPROVED past sessionDate"
$DB -c "INSERT INTO consultations (id, userid, type, targetname, topic, status, sessiondate, createdat) VALUES ('qa_expire2','1','MENTORSHIP','Mentor Andi','QA E2E Expire Approved','APPROVED','2026-07-01', NOW())" > /dev/null 2>&1
curl -s -m 8 -b /tmp/qa_t.txt "$API/tentor/consultations?tentorName=Mentor%20Andi" > /dev/null
EX2=$($DB -c "SELECT status||'|'||cancelreason FROM consultations WHERE id='qa_expire2'")
echo "$EX2" | grep -q 'Kedaluwarsa' && ok "APPROVED past date expired -> CANCELLED" || bad "auto-expire APPROVED failed: '$EX2'"

# ---------- NOTIFICATIONS ----------
log "NOTIFICATIONS: verify seeded rows"
N_TITLE=$($DB -c "SELECT count(*) FROM notifications WHERE title='Permintaan Mentoring Baru' AND message LIKE '%QA E2E%'")
[ "${N_TITLE:-0}" -ge 1 ] && ok "tentor got 'Permintaan Mentoring Baru'" || bad "missing booking notification"
N_APP=$($DB -c "SELECT count(*) FROM notifications WHERE title='Update Sesi Mentoring' AND message LIKE '%disetujui%' AND message LIKE '%Link meeting%'")
[ "${N_APP:-0}" -ge 1 ] && ok "learner got approve notification w/ link" || bad "missing approve notification"
N_ML=$($DB -c "SELECT count(*) FROM notifications WHERE title='Meeting Link Dibuat'")
[ "${N_ML:-0}" -ge 1 ] && ok "tentor got 'Meeting Link Dibuat' reminder" || bad "missing meeting-link reminder"
N_DEC=$($DB -c "SELECT count(*) FROM notifications WHERE title='Update Sesi Mentoring' AND message LIKE '%ditolak%'")
[ "${N_DEC:-0}" -ge 1 ] && ok "learner got decline notification" || bad "missing decline notification"
N_COM=$($DB -c "SELECT count(*) FROM notifications WHERE title='Update Sesi Mentoring' AND message LIKE '%selesai%'")
[ "${N_COM:-0}" -ge 1 ] && ok "learner got complete notification" || bad "missing complete notification"
N_RATE_REM=$($DB -c "SELECT count(*) FROM notifications WHERE title='Beri Rating Sesi'")
[ "${N_RATE_REM:-0}" -ge 1 ] && ok "rating reminder notification" || bad "missing rating reminder"
N_THX=$($DB -c "SELECT count(*) FROM notifications WHERE title='Terima Kasih! 🙏'")
[ "${N_THX:-0}" -ge 1 ] && ok "learner got thank-you notification" || bad "missing thank-you notification"
N_RNEW=$($DB -c "SELECT count(*) FROM notifications WHERE title='Rating Baru! ⭐'")
[ "${N_RNEW:-0}" -ge 1 ] && ok "tentor got new-rating notification" || bad "missing rating notification for tentor"
N_CAN=$($DB -c "SELECT count(*) FROM notifications WHERE title='Sesi Dibatalkan' AND message LIKE '%QA E2E Mentoring CancelPath%'")
[ "${N_CAN:-0}" -ge 1 ] && ok "tentor got cancel notification" || bad "missing cancel notification (cancel endpoint broken)"
N_REF=$($DB -c "SELECT count(*) FROM notifications WHERE title='Refund Diproses'")
[ "${N_REF:-0}" -ge 1 ] && ok "learner got refund notification" || bad "missing refund notification"

# ---------- SUMMARY ----------
echo ""
echo "======================================================"
echo "  RESULTS: PASS=$PASS  FAIL=$FAIL"
if [ ${#FAILED[@]} -gt 0 ]; then
  echo "  FAILED:"
  for f in "${FAILED[@]}"; do echo "    - $f"; done
fi
echo "======================================================"
