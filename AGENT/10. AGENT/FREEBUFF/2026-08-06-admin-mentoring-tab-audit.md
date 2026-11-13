# 2026-08-06 — Admin Mentoring Tab: One-Tab Multi-Card Dashboard

## Request
User asked whether the admin-side "Manajemen Mentoring" tab already reflects data from the tentor
and learner sides. Audit found it only showed sessions (partially), with real gaps. User requested:
**one tab, multi-cards, showing rows of data from both learner and tentor sides.**

## Audit findings (verified live, not guessed)
| Check | Result |
|---|---|
| Admin login (`alex@jagoai.com`) → `GET /api/tentor/consultations` | ✅ Admin sees ALL 11 sessions (John Doe + Mentor Andi), all statuses |
| Column casing (pool `restoreKeyCase`) | ✅ camelCase (`targetname→targetName`, etc.) |
| Learner name column | ❌ Admin page read `learnerName` but API returns `studentName` → names never showed |
| Revenue stat | ❌ Computed from `consultations.price` = null everywhere → always Rp 0 |
| Real money | ❌ Lives in `transactions` (CONSULTATION COMPLETED): **Rp 92.5M gross / Rp 74.02M mentor share / 5 paid** |
| Blocked days (tentor side) | ❌ No admin visibility at all (2 exist in DB) |
| Availability slots (tentor side) | ❌ No admin visibility (0 active currently) |
| Non-admin access | ✅ Tentor gets 403 on new endpoint |

## Changes
### server/routes/mentoring.routes.ts
- New `GET /api/admin/mentoring-overview` (admin-only guard):
  - `blockedDays` — all mentors' blocked days (`mentor_blocked_days`)
  - `slots` — all active availability slots (`consultation_slots`, `isactive=true`)
  - `revenue` — per-mentor CONSULTATION COMPLETED transactions (gross + mentorShare + paidCount)
  - `totalRevenue`, `paidCount`, `mentorCount`
- Used **quoted camelCase aliases** (`"mentorName"`, `"blockDate"`, ...) because
  `consultation_slots` / `mentor_blocked_days` columns are NOT in the COLUMN_CASE map
  (slotstart, block_date, mentor_id...). Caught live: `mentor_name` (blocked days) vs
  `mentorname` (slots) — different casing per table, both correct now.

### src/admin/pages/Mentoring.tsx (full rebuild)
- **Multi-card dashboard, one tab:**
  1. Hero + 6 quick stats (Total / Pending / Active / Done / **Paid** / **Revenue**)
  2. Sub-metrics row: mentors with payments, blocked-day count, active slots count
  3. **Revenue per mentor** card (gross + mentor share, from transactions)
  4. **Sessions table** — fixed `learnerName → studentName` bug, added **isPaid badge**, CSV uses studentName
  5. **Blocked days** card (tentor side) — mentor, date, time range, reason
  6. **Availability slots** card (tentor side) — mentor, day, time, fee, duration, AUTO badge
- Paid count + revenue share one source of truth (transactions) — reviewer feedback applied.

## Validation
- `npx tsc --noEmit` → **0 errors**
- Live curl (admin session): endpoint returns `totalRevenue 92525000 | paidCount 5 | mentorCount 2`,
  revenue rows with correct camelCase, blockedDays 2 rows, slots []
- Tentor session → **403** on admin endpoint ✓
- Vite transform of `Mentoring.tsx` → 200 (hot-reload ready)
- Code review passed (both follow-ups: paidCount source-of-truth, dead state — applied)

## Files changed
- `server/routes/mentoring.routes.ts` (+1 admin endpoint)
- `src/admin/pages/Mentoring.tsx` (rebuilt)

## Notes for next session
- `consultation_slots` has 0 active rows — mentoring availability was never configured in this DB.
  When tentors set slots, they will automatically appear in the admin slots card (no code change needed).
- Same class of bug as yesterday: raw lowercase/underscored columns leaking into UI. The two new
  tables (slots, blocked days) are missing from `columnCase.generated.ts` — the new endpoint works
  around it with quoted aliases, but `npm run gen:column-case` would be a permanent fix.
