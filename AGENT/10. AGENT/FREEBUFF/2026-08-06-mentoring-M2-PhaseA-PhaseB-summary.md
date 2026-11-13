# Mentoring Module — M2 / Phase A / Phase B (2026-08-06)

Context: `learnerProfile.routes.ts` was restored to git HEAD, then all intended fixes were
re-applied cleanly via a CRLF-aware Node script (exact line ranges) + the VS Code editor.
Server runs on **PostgreSQL (port 5434)**, API on **3005** (`tsx server/index.ts`).

## Plan (what was applied)

### M2 — IDOR / ownership guards
`server/routes/learnerProfile.routes.ts`
- `GET /api/users/:userId/consultations` → 401 if `!req.user`; **403** if `req.user.id !== userId && role !== 'admin'`.
- `GET /api/users/:userId/transactions` → same guard.
- *(M2 was the scope; `mentoring.routes.ts` also carries `GET/PUT /api/consultations/:id`
  mentor-ownership guards already applied in this session — not re-tested live.)*

### Phase A — Transaction removal (pay-after-approval)
`POST /api/consultations` booking handler: the entire
`// Buat transaksi jika ada harga ... if (price && targetName && type === 'MENTORSHIP')` INSERT-block
was removed. Bookings no longer create a `transactions` row at booking time. Notification
reworded: `Sesi Konsultasi Terjadwal` → `Permintaan Sesi Terkirim` ("…Menunggu konfirmasi tentor…").

### Phase B — Booking / schedule integrity
`POST /api/consultations`, before the `INSERT INTO consultations`:
1. **Date window** — past date → `400`; > today+14d → `400`; else OK.
2. **Hour parse** — extract start/end hour from `sessionTime` (e.g. `"09:00 - 10:00 WIB"`).
3. **Slot conflict (EC1/EC14 + used-slot)** — `SELECT … WHERE targetName=? AND sessionDate=? AND sessionTime=? AND status IN ('SCHEDULED','APPROVED','COMPLETED')` → 409 `Slot sudah dipesan`. (The `+COMPLETED` is the new protection against re-booking a finished slot.)
4. **Blocked-day overlap (EC16, restored)** — query `mentor_blocked_days WHERE mentor_id=? AND block_date=?`; reject (409 `BLOCKED_TIME:…`) when the session's `[start,end)` overlaps a blocked `[block_start,block_end)` (or the whole day when `block_start` is null).
- `mentor_blocked_days` schema (in `server/db/init.ts`, committed) matches the query:
  `id, mentor_id, mentor_name, block_date(DATE), block_start(TIME), block_end(TIME), reason, created_at`.

## Execution / verification

- **`npx tsc --noEmit` → 0 errors** for `learnerProfile.routes.ts` (and the whole project).
- **Live end-to-end** (script `scripts/live_phaseb.ts`, run via `npx tsx` against a freshly
  started `tsx server/index.ts` on 3005 + Postgres 5434):

| # | Scenario | Expected | Got |
|---|----------|----------|-----|
| B1 | past date | 400 "sudah lewat" | ✅ 400 |
| B2 | +15 days | 400 "2 minggu ke depan" | ✅ 400 |
| B3 | valid free slot | 201 | ✅ 201 |
| B4 | re-book SCHEDULED slot | 409 "Slot sudah dipesan" | ✅ 409 |
| B7 | re-book COMPLETED slot | 409 | ✅ 409 (confirms `+COMPLETED`) |
| B5 | session overlaps blocked range (10-11 vs 09-11) | 409 BLOCKED_TIME | ✅ 409 |
| B6 | session outside blocked range (12-13 vs 09-11) | 201 | ✅ 201 |
| Phase A | no `transactions` row created by a booking (`before==after`) | 0 delta | ✅ |
| M2 | admin reads own consultations | 200 | ✅ |
| M2 | no cookie | 401 | ✅ |
| M2 | learner reads another user's | 403 | ✅ |
| M2 | learner reads own | 200 | ✅ |

**Result: 17 passed, 1 failed.**

### The 1 failure — pre-existing, NOT a regression
`M2 admin reads transactions` → **500 `column e.mentorname does not exist`**.
Root cause: the `GET /api/users/:userId/transactions` handler (lines 248-254, **unchanged HEAD
code**) joins `events` and selects `e.mentorName`, but the `events` table has no `mentorname`
column (Postgres folds `mentorName`→`mentorname`). My M2 guard (lines 230-234) is correct — it
let the admin through to this pre-existing bug. **Out of scope** for M2/Phase A/Phase B; the
guard itself is verified (401/403/200 paths all pass). Fix if desired: add `mentorname` to the
`events` table in `init.ts` or drop/rename that column reference.

## Reproduce
```
cd "D:\1. ASET JAGOAI\2. VIBE CODED\jagoaischool"
# (Postgres on 5434 must be up; server boots + inits DB on start)
<start> node --require .../tsx/dist/preflight.cjs --import .../loader.mjs server/index.ts   # listens 3005
npx tsx scripts/live_phaseb.ts        # prints PASS/FAIL per scenario; 17/18
npx tsc --noEmit && echo clean        # 0 errors
# probe-only (schema + sample data):  npx tsx scripts/_dbg2.ts
```
Note: `POST /api/consultations` is rate-limited (10/15 min per ip+user). `live_phaseb.ts`
self-cleans its own booking data and keeps bookings ≤10, so re-runs are idempotent — but restart
the server (resets the in-memory bucket) if you hit `429`.

## Files touched
- `server/routes/learnerProfile.routes.ts` — M2 guards, Phase A removal + notification reword, Phase B window/hour/parse/COMPLETED/blocked-overlap.
- `server/db/init.ts` — unchanged in this pass (already had `mentor_blocked_days`).
- `scripts/live_phaseb.ts` — live test (M2 + Phase A + Phase B).
- `scripts/_dbg2.ts`, `scripts/_repro.ts` — diagnostics (scratch).
- scratch helpers in `C:\Users\User\`: `apply_conflict.js`, `fix_indent.js`.
