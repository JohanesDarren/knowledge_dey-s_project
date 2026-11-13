#!/bin/bash
# Focused FLOW5 verification: mentor application -> admin approve/reject
API=http://localhost:3005/api
DB="docker exec jagoai_postgres psql -U jagoai -d jago_ai_school -t"
PASS=0; FAIL=0

log()  { echo -e "\n── $1"; }
ok()   { PASS=$((PASS+1)); echo "  ✅ PASS: $1"; }
bad()  { FAIL=$((FAIL+1)); echo "  ❌ FAIL: $1"; }
check() { if [ "$2" = "$3" ]; then ok "$1"; else bad "$1 (got '$2', want '$3')"; fi; }

# Full bcrypt hash of budi (password123), written without backslashes
HASH='$2b$10$63PcJNueBXiKSKKOOnamB.u/2peYkPAjnDjhvCl12d6QkO6WUAiam'

seed_user() {
  $DB -c "DELETE FROM users WHERE id='$1'" > /dev/null 2>&1
  $DB -c "INSERT INTO users (id, name, email, role, password, status) VALUES ('$1','$3','$2','learner','$HASH','active')" > /dev/null 2>&1
}

# reset rate limits so budi is clean
$DB -c "DELETE FROM rate_limits" > /dev/null 2>&1
rm -f /tmp/qa_a.txt /tmp/qa_m1.txt /tmp/qa_m2.txt
curl -s -m 8 -c /tmp/qa_a.txt -H 'Content-Type: application/json' -d '{"email":"alex@jagoai.com","password":"jagoai_dev_admin_2026"}' $API/auth/login > /dev/null

# --- applicant 1: register WITH cvUrl ---
log "FLOW5: applicant 1 register WITH cvUrl"
seed_user "qa_mentor1" "qa_mentor1@test.local" "QA Mentor One"
curl -s -m 8 -c /tmp/qa_m1.txt -H 'Content-Type: application/json' -d '{"email":"qa_mentor1@test.local","password":"password123"}' $API/auth/login > /dev/null 2>&1
CODE=$(curl -s -m 8 -b /tmp/qa_m1.txt -X POST $API/mentors/register -H 'Content-Type: application/json' -d '{"bio":"QA bio","expertise":["AI"],"cvUrl":"https://cv.test/x.pdf"}' -o /dev/null -w '%{http_code}')
check "register WITH cvUrl (doc: 200)" "$CODE" "200"
ST=$($DB -c "SELECT status FROM users WHERE id='qa_mentor1'")
echo "  status after register-with-cv: '$ST'"

# --- applicant 1b: register WITHOUT cvUrl (retry, resets to PENDING_MENTOR) ---
log "FLOW5: applicant 1 register WITHOUT cvUrl"
$DB -c "UPDATE users SET status='active' WHERE id='qa_mentor1'" > /dev/null 2>&1
CODE2=$(curl -s -m 8 -b /tmp/qa_m1.txt -X POST $API/mentors/register -H 'Content-Type: application/json' -d '{"bio":"QA bio no cv"}' -o /dev/null -w '%{http_code}')
check "register WITHOUT cvUrl (200)" "$CODE2" "200"

# --- admin approve ---
log "E14: admin APPROVE applicant 1"
APR=$(curl -s -m 8 -b /tmp/qa_a.txt -X PUT $API/admin/mentors/qa_mentor1/approve -H 'Content-Type: application/json' -d '{"action":"APPROVE"}')
echo "  approve response: $APR"
ROLE=$($DB -c "SELECT role||'|'||status FROM users WHERE id='qa_mentor1'")
check "role->tentor status->Aktif" "$(echo $ROLE)" "tentor|Aktif"
N_APPR=$($DB -c "SELECT count(*) FROM notifications WHERE userid='qa_mentor1' AND title='Pengajuan Mentor Disetujui'")
[ "${N_APPR:-0}" -ge 1 ] && ok "approval notification seeded" || bad "missing approval notification"

# --- applicant 2: reject ---
log "E14b: admin REJECT applicant 2"
seed_user "qa_mentor2" "qa_mentor2@test.local" "QA Mentor Two"
curl -s -m 8 -c /tmp/qa_m2.txt -H 'Content-Type: application/json' -d '{"email":"qa_mentor2@test.local","password":"password123"}' $API/auth/login > /dev/null 2>&1
curl -s -m 8 -b /tmp/qa_m2.txt -X POST $API/mentors/register -H 'Content-Type: application/json' -d '{"bio":"QA bio two"}' > /dev/null
REJ=$(curl -s -m 8 -b /tmp/qa_a.txt -X PUT $API/admin/mentors/qa_mentor2/approve -H 'Content-Type: application/json' -d '{"action":"REJECT","reason":"Kualifikasi belum mencukupi"}' -o /dev/null -w '%{http_code}')
check "E14b reject (doc: 200)" "$REJ" "200"

echo ""
echo "==== FLOW5 RESULTS: PASS=$PASS FAIL=$FAIL ===="
