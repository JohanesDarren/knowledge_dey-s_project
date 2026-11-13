#!/bin/bash
# QA E2E — Complain feature fixes (run from jagoaischool root)
set -u
API="http://localhost:3005"
L=/tmp/qa_fix_l.txt; A=/tmp/qa_fix_a.txt; ANON=/tmp/qa_fix_anon.txt
rm -f $L $A $ANON
PASS=0; FAIL=0
ok() { PASS=$((PASS+1)); echo "  ✅ $1"; }
bad() { FAIL=$((FAIL+1)); echo "  ❌ $1"; }

echo "═══════════ 1. AUTH ═══════════"
curl -s -m 5 -c $L -H 'Content-Type: application/json' -d '{"email":"budi.s@email.com","password":"password123"}' $API/api/auth/login > /dev/null
curl -s -m 5 -c $A -H 'Content-Type: application/json' -d '{"email":"alex@jagoai.com","password":"jagoai_dev_admin_2026"}' $API/api/auth/login > /dev/null

echo "═══════════ 2. CONFIG (WA + email) ═══════════"
CFG=$(curl -s -m 5 $API/api/support/config)
WA=$(echo "$CFG" | python -c "import sys,json; print(json.load(sys.stdin).get('whatsapp',''))")
EM=$(echo "$CFG" | python -c "import sys,json; print(json.load(sys.stdin).get('email',''))")
[ "$WA" = "6282115190863" ] && ok "config whatsapp = 6282115190863" || bad "config whatsapp = $WA (expect 6282115190863)"
[ "$EM" = "jagoai.business@gmail.com" ] && ok "config email = jagoai.business@gmail.com" || bad "config email = $EM"

echo "═══════════ 3. CREATE + ticketNo ═══════════"
RESP=$(curl -s -m 5 -b $L -H 'Content-Type: application/json' -d '{"subject":"QA fix: delete guard","message":"qa_fix_delete_guard","category":"TECHNICAL","priority":"URGENT"}' $API/api/support)
ID=$(echo "$RESP" | python -c "import sys,json; print(json.load(sys.stdin).get('id',''))")
TNO=$(echo "$RESP" | python -c "import sys,json; print(json.load(sys.stdin).get('ticketNo',''))")
[ -n "$ID" ] && ok "ticket created id=$ID" || bad "ticket create failed: $RESP"
[ "$TNO" = "JGS-$ID" ] && ok "POST returns ticketNo = JGS-<id>" || bad "POST ticketNo = $TNO (expect JGS-$ID)"

echo "═══════════ 4. LIST includes ticketNo ═══════════"
MYT=$(curl -s -m 5 -b $L $API/api/support)
HAS_TNO=$(echo "$MYT" | python -c "import sys,json; d=json.load(sys.stdin); t=[x for x in d if x.get('id')=='$ID']; print(t[0].get('ticketNo','') if t else '')")
[ "$HAS_TNO" = "JGS-$ID" ] && ok "GET /api/support includes ticketNo" || bad "GET /api/support ticketNo missing: $HAS_TNO"
ALLT=$(curl -s -m 5 -b $A $API/api/support/all)
HAS_TNO2=$(echo "$ALLT" | python -c "import sys,json; d=json.load(sys.stdin); t=[x for x in d if x.get('id')=='$ID']; print(t[0].get('ticketNo','') if t else '')")
[ "$HAS_TNO2" = "JGS-$ID" ] && ok "GET /api/support/all includes ticketNo" || bad "GET all ticketNo missing"

echo "═══════════ 5. DELETE GUARD (must 400 while OPEN) ═══════════"
CODE=$(curl -s -m 5 -b $A -o /dev/null -w '%{http_code}' -X DELETE $API/api/support/$ID)
[ "$CODE" = "400" ] && ok "DELETE open ticket → 400 (guard works)" || bad "DELETE open ticket → $CODE (expect 400)"

echo "═══════════ 6. ADMIN ACTIONS → NOTIFICATIONS ═══════════"
# Resolve → notify
curl -s -m 5 -b $A -H 'Content-Type: application/json' -d '{"status":"IN_PROGRESS"}' -X PUT $API/api/support/$ID > /dev/null
curl -s -m 5 -b $A -H 'Content-Type: application/json' -d '{"status":"RESOLVED"}' -X PUT $API/api/support/$ID > /dev/null
curl -s -m 5 -b $A -H 'Content-Type: application/json' -d '{"reply":"qa_fix_reply_ok"}' -X PUT $API/api/support/$ID > /dev/null
NOTIFS=$(curl -s -m 5 -b $L $API/api/users/1/notifications)
python - "$NOTIFS" <<'PY' > /tmp/qa_fix_notif.txt
import sys, json
try:
    d = json.loads(sys.argv[1])
except Exception:
    d = []
items = d if isinstance(d, list) else (d.get('notifications') or d.get('items') or [])
print('count:', len(items))
for n in items[:6]:
    print('-', n.get('title'), '|', (n.get('message') or '')[:120])
PY
grep -q "diproses" /tmp/qa_fix_notif.txt && ok "notification: IN_PROGRESS seeded" || bad "no IN_PROGRESS notification"
grep -q "selesai" /tmp/qa_fix_notif.txt && ok "notification: RESOLVED seeded" || bad "no RESOLVED notification"
grep -q "qa_fix_reply_ok" /tmp/qa_fix_notif.txt && ok "notification: reply seeded" || bad "no reply notification"

echo "═══════════ 7. DELETE RESOLVED → 200 + owner notified ═══════════"
CODE2=$(curl -s -m 5 -b $A -o /dev/null -w '%{http_code}' -X DELETE $API/api/support/$ID)
[ "$CODE2" = "200" ] && ok "DELETE resolved ticket → 200" || bad "DELETE resolved → $CODE2 (expect 200)"
LEFT=$(curl -s -m 5 -b $L $API/api/support | python -c "import sys,json; d=json.load(sys.stdin); print(sum(1 for x in d if x.get('id')=='$ID'))")
[ "$LEFT" = "0" ] && ok "ticket removed from list" || bad "ticket still present"
NOTIFS2=$(curl -s -m 5 -b $L $API/api/users/1/notifications)
echo "$NOTIFS2" | grep -q "dihapus" && ok "notification: delete seeded" || bad "no delete notification"

echo "═══════════ 8. RBAC: DELETE as learner → 403 ═══════════"
# create a second ticket to try deleting as learner
R2=$(curl -s -m 5 -b $L -H 'Content-Type: application/json' -d '{"subject":"QA fix rbac","message":"qa_fix_rbac","priority":"NORMAL"}' $API/api/support)
ID2=$(echo "$R2" | python -c "import sys,json; print(json.load(sys.stdin).get('id',''))")
# learner can't resolve; try direct DELETE (should be 403 even if OPEN)
CODE3=$(curl -s -m 5 -b $L -o /dev/null -w '%{http_code}' -X DELETE $API/api/support/$ID2)
[ "$CODE3" = "403" ] && ok "learner DELETE → 403 (RBAC)" || bad "learner DELETE → $CODE3 (expect 403)"
# clean up second ticket as admin
curl -s -m 5 -b $A -H 'Content-Type: application/json' -d '{"status":"RESOLVED"}' -X PUT $API/api/support/$ID2 > /dev/null
curl -s -m 5 -b $A -o /dev/null -X DELETE $API/api/support/$ID2

echo ""
echo "═══════════ RESULT: $PASS passed, $FAIL failed ═══════════"
