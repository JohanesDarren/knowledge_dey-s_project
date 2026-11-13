#!/bin/bash
# ─── E2E validation: endpoint-first additions — Complain & Feedback module ───
API=http://localhost:3005
CT='Content-Type: application/json'
PASS=0; FAIL=0
chk() { if [ "$2" = "$3" ]; then PASS=$((PASS+1)); echo "PASS  $1  (got $3)"; else FAIL=$((FAIL+1)); echo "FAIL  $1  (expected $2, got $3)"; fi }
contains() { if echo "$3" | grep -q "$2"; then PASS=$((PASS+1)); echo "PASS  $1  (contains $2)"; else FAIL=$((FAIL+1)); echo "FAIL  $1  (missing $2 in: $(echo "$3" | head -c 120))"; fi }

TS=$(date +%s)
# Learner 2 is seeded directly (register endpoint has a pre-existing `referredby` bug):
# we copy budi's password hash so login works with the same password.
EMAIL2='qa_l2_temp@email.com'
PWD2='password123'

echo "════════ 1. PUBLIC + UNAUTH ════════"
chk "config public (no auth)" 200 "$(curl -s -o /dev/null -w '%{http_code}' $API/api/support/config)"
chk "ecol/mine unauth -> 401" 401 "$(curl -s -o /dev/null -w '%{http_code}' $API/api/ecol/mine)"
chk "support detail unauth -> 401" 401 "$(curl -s -o /dev/null -w '%{http_code}' $API/api/support/someid)"

echo "════════ 2. SEED LEARNER 2 (copies budi hash) ════════"
docker exec jagoai_postgres psql -U jagoai -d jago_ai_school -c "INSERT INTO users (id, name, email, password, role, dateofbirth, registerdate) SELECT 'qa_l2_temp', 'QA E2E L2', 'qa_l2_temp@email.com', password, 'learner', '2010-01-01', '2026-08-03' FROM users WHERE email='budi.s@email.com' ON CONFLICT (id) DO NOTHING" > /dev/null 2>&1
chk "seed learner2 row" "1" "$(docker exec jagoai_postgres psql -U jagoai -d jago_ai_school -t -A -c "SELECT count(*) FROM users WHERE email='qa_l2_temp@email.com'" | tr -d ' ')"

echo "════════ 3. LEARNER (budi) — /mine READS ════════"
curl -s -c /tmp/l1.txt -H "$CT" -d '{"email":"budi.s@email.com","password":"password123"}' $API/api/auth/login > /dev/null
chk "GET /api/ecol/mine" 200 "$(curl -s -o /dev/null -w '%{http_code}' -b /tmp/l1.txt $API/api/ecol/mine)"
chk "GET /api/tentor-ratings/mine" 200 "$(curl -s -o /dev/null -w '%{http_code}' -b /tmp/l1.txt $API/api/tentor-ratings/mine)"
chk "GET /api/learning-path-feedback/mine" 200 "$(curl -s -o /dev/null -w '%{http_code}' -b /tmp/l1.txt $API/api/learning-path-feedback/mine)"
chk "GET /api/feedback/mine" 200 "$(curl -s -o /dev/null -w '%{http_code}' -b /tmp/l1.txt $API/api/feedback/mine)"

echo "════════ 4. LEARNER CREATES FEEDBACK + RATING ════════"
R1BODY=$(curl -s -w '\n%{http_code}' -b /tmp/l1.txt -H "$CT" -d '{"tentorId":"qa_e2e_tentor","courseId":"qa_e2e_course","rating":5,"reviewText":"qa_e2e_tentor_review","teachingSkill":4,"communication":4,"helpfulness":5}' $API/api/tentor-ratings)
R1CODE=$(echo "$R1BODY" | tail -1)
chk "POST tentor-ratings 201" 201 "$R1CODE"
R1ID=$(echo "$R1BODY" | head -1 | grep -o '"id":"[^"]*"' | head -1 | cut -d'"' -f4)
chk "POST tentor-ratings dup -> 409" 409 "$(curl -s -o /dev/null -w '%{http_code}' -b /tmp/l1.txt -H "$CT" -d '{"tentorId":"qa_e2e_tentor","courseId":"qa_e2e_course","rating":5}' $API/api/tentor-ratings)"
MINE1=$(curl -s -b /tmp/l1.txt $API/api/tentor-ratings/mine)
contains "tentor-ratings/mine includes new rating (route-order)" "qa_e2e_tentor" "$MINE1"

R2BODY=$(curl -s -w '\n%{http_code}' -b /tmp/l1.txt -H "$CT" -d '{"courseId":"qa_e2e_course","overallRating":5,"feedbackText":"qa_e2e_ecol"}' $API/api/ecol)
R2CODE=$(echo "$R2BODY" | tail -1)
chk "POST ecol 201" 201 "$R2CODE"
R2ID=$(echo "$R2BODY" | head -1 | grep -o '"id":"[^"]*"' | head -1 | cut -d'"' -f4)
chk "POST ecol dup -> 409" 409 "$(curl -s -o /dev/null -w '%{http_code}' -b /tmp/l1.txt -H "$CT" -d '{"courseId":"qa_e2e_course","overallRating":5}' $API/api/ecol)"
contains "ecol/mine includes new submission" "qa_e2e_course" "$(curl -s -b /tmp/l1.txt $API/api/ecol/mine)"

R3BODY=$(curl -s -w '\n%{http_code}' -b /tmp/l1.txt -H "$CT" -d '{"learningPathId":"qa_e2e_lp","rating":4,"feedbackText":"qa_e2e_lp"}' $API/api/learning-path-feedback)
R3CODE=$(echo "$R3BODY" | tail -1)
chk "POST learning-path-feedback 201" 201 "$R3CODE"
R3ID=$(echo "$R3BODY" | head -1 | grep -o '"id":"[^"]*"' | head -1 | cut -d'"' -f4)
chk "POST learning-path-feedback dup -> 409" 409 "$(curl -s -o /dev/null -w '%{http_code}' -b /tmp/l1.txt -H "$CT" -d '{"learningPathId":"qa_e2e_lp","rating":4}' $API/api/learning-path-feedback)"
contains "learning-path-feedback/mine includes new" "qa_e2e_lp" "$(curl -s -b /tmp/l1.txt $API/api/learning-path-feedback/mine)"

R4BODY=$(curl -s -w '\n%{http_code}' -b /tmp/l1.txt -H "$CT" -d '{"category":"GENERAL","rating":4,"feedbackText":"qa_e2e_platform"}' $API/api/feedback)
R4CODE=$(echo "$R4BODY" | tail -1)
chk "POST feedback 201" 201 "$R4CODE"
R4ID=$(echo "$R4BODY" | head -1 | grep -o '"id":"[^"]*"' | head -1 | cut -d'"' -f4)
contains "feedback/mine includes new" "qa_e2e_platform" "$(curl -s -b /tmp/l1.txt $API/api/feedback/mine)"

echo "════════ 5. SUPPORT TICKET DETAIL (owner/admin/cross-owner) ════════"
T1BODY=$(curl -s -w '\n%{http_code}' -b /tmp/l1.txt -H "$CT" -d '{"subject":"QA API E2E ticket","message":"qa_e2e_ticket_msg","priority":"URGENT","category":"TECHNICAL"}' $API/api/support)
T1CODE=$(echo "$T1BODY" | tail -1)
chk "POST support 201" 201 "$T1CODE"
T1ID=$(echo "$T1BODY" | head -1 | grep -o '"id":"[^"]*"' | head -1 | cut -d'"' -f4)
chk "owner GET /api/support/:id" 200 "$(curl -s -o /dev/null -w '%{http_code}' -b /tmp/l1.txt $API/api/support/$T1ID)"

curl -s -c /tmp/l2.txt -H "$CT" -d "{\"email\":\"$EMAIL2\",\"password\":\"$PWD2\"}" $API/api/auth/login > /dev/null
chk "cross-owner GET /api/support/:id -> 403" 403 "$(curl -s -o /dev/null -w '%{http_code}' -b /tmp/l2.txt $API/api/support/$T1ID)"

echo "════════ 6. ADMIN: FILTER, DETAIL, DELETE GUARDS ════════"
curl -s -c /tmp/a1.txt -H "$CT" -d '{"email":"alex@jagoai.com","password":"jagoai_dev_admin_2026"}' $API/api/auth/login > /dev/null
chk "admin GET /api/support/:id" 200 "$(curl -s -o /dev/null -w '%{http_code}' -b /tmp/a1.txt $API/api/support/$T1ID)"
ALL=$(curl -s -b /tmp/a1.txt "$API/api/support/all?status=OPEN&priority=URGENT&category=TECHNICAL")
contains "filtered support/all includes ticket" "$T1ID" "$ALL"

chk "learner DELETE tentor-rating -> 403" 403 "$(curl -s -o /dev/null -w '%{http_code}' -X DELETE -b /tmp/l1.txt $API/api/tentor-ratings/$R1ID)"
chk "admin DELETE tentor-rating -> 200" 200 "$(curl -s -o /dev/null -w '%{http_code}' -X DELETE -b /tmp/a1.txt $API/api/tentor-ratings/$R1ID)"
chk "admin DELETE ecol -> 200" 200 "$(curl -s -o /dev/null -w '%{http_code}' -X DELETE -b /tmp/a1.txt $API/api/ecol/$R2ID)"
chk "admin DELETE lp-feedback -> 200" 200 "$(curl -s -o /dev/null -w '%{http_code}' -X DELETE -b /tmp/a1.txt $API/api/learning-path-feedback/$R3ID)"
chk "admin DELETE feedback -> 200" 200 "$(curl -s -o /dev/null -w '%{http_code}' -X DELETE -b /tmp/a1.txt $API/api/feedback/$R4ID)"
chk "admin DELETE missing ecol -> 404" 404 "$(curl -s -o /dev/null -w '%{http_code}' -X DELETE -b /tmp/a1.txt $API/api/ecol/does_not_exist)"
chk "admin DELETE OPEN ticket -> 400" 400 "$(curl -s -o /dev/null -w '%{http_code}' -X DELETE -b /tmp/a1.txt $API/api/support/$T1ID)"
chk "admin RESOLVE ticket -> 200" 200 "$(curl -s -o /dev/null -w '%{http_code}' -X PUT -b /tmp/a1.txt -H "$CT" -d '{"status":"RESOLVED"}' $API/api/support/$T1ID)"
chk "admin DELETE RESOLVED ticket -> 200" 200 "$(curl -s -o /dev/null -w '%{http_code}' -X DELETE -b /tmp/a1.txt $API/api/support/$T1ID)"

echo "════════ 7. CLEANUP ════════"
docker exec jagoai_postgres psql -U jagoai -d jago_ai_school -c "DELETE FROM users WHERE email='qa_l2_temp@email.com'" -c "DELETE FROM notifications WHERE message LIKE '%qa_e2e%' OR message LIKE '%QA API E2E%'" > /dev/null 2>&1
echo "  (learner2 + QA notifications removed)"

echo "════════ RESULT ════════"
echo "PASS=$PASS FAIL=$FAIL"
