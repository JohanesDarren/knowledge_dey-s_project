# 🔧 Implementation Plan — Fix Complain (Support Hub) Feature Issues

**Module Owner:** Darren
**Project:** JagoAI School
**Source:** `Testing Complain an Feedback + Rating.txt` (manual test findings)
**Status:** ✅ IMPLEMENTED & VALIDATED — 2026-08-03
**Date:** 2026-08-03

---

## 0. Executive summary

The manual test found **9 issues** across the Learner Support Hub and the Admin Ticket Desk. All are fixable within the existing architecture (no schema rework, no new libraries). The plan below maps each issue to concrete code changes, new i18n keys, DB updates, and a validation recipe.

**Estimated scope:** 2 backend files, 3 frontend files, 4 locale files, 2 DB rows, 1 RBAC rule.

---

## 1. Current state (verified during investigation)

| Area | Current value | Required value |
|:---|:---|:---|
| WhatsApp (DB `app_settings`) | `6281234567890` | `6282115190863` (i.e. +62-821-1519-0863) |
| WhatsApp (server fallback ×1, learner default ×1, Settings default ×1) | `6281234567890` | `6282115190863` |
| Email (server fallback ×2, learner default ×1, Settings default ×1) | `admin.jagoaischool@gmail.com` | `jagoai.business@gmail.com` |
| Email (DB `app_settings`) | *(row missing — falls back)* | Insert `supportEmail = jagoai.business@gmail.com` |
| Admin `support.badge` string (id + en) | `🎧 LOKET SUPPORT & BANTUAN TIKET` | Remove emoji → `LOKET SUPPORT & BANTUAN TIKET` |
| Ticket ID | `genId()` numeric (unique) but **never shown to anyone** | Display a human-friendly ticket number in UI + notifications |
| Admin filters | status + category only | **+ priority filter** (Semua / Urgent / Normal) |
| Admin delete | ❌ does not exist (no route, no button) | `DELETE /api/support/:id`, button enabled **only for RESOLVED** |
| Admin → user notifications | only on **reply** | notify on **every** admin action (reply, in-progress, resolve, reopen, delete) |

---

## 2. Issue-by-issue fix plan

### 🔵 LEARNER PAGE

---

#### L1. WhatsApp number must be `+62-821-1519-0863` and auto-direct to the app
**Root cause:** wrong value stored + wrong defaults in 3 places.
**Fix:**
1. **DB:** `UPDATE app_settings SET svalue='6282115190863' WHERE skey='supportWhatsApp'`
2. **`server/routes/support.routes.ts`:** change fallback `'6281234567890'` → `'6282115190863'` (line ~13)
3. **`src/learner/pages/support/Support.tsx`:** change default state `whatsapp: '6281234567890'` → `'6282115190863'`
4. **`src/admin/pages/Settings.tsx`:** change default state + placeholder → `6282115190863`
5. **Display formatting:** the page currently renders `+{whatsapp.replace(/^0/,'')}` → shows `+6282115190863`. Add a small formatter so it displays **`+62-821-1519-0863`** (grouped), e.g. `formatWhatsApp('6282115190863')` → `+62-821-1519-0863`.
6. **wa.me link already correct:** `https://wa.me/6282115190863?text=...` auto-opens the WhatsApp app → no code change needed, just the number.

---

#### L2. Email must be `jagoai.business@gmail.com`
**Root cause:** wrong defaults in 4 places + no DB row.
**Fix:**
1. **DB:** `INSERT INTO app_settings (skey, svalue, updatedAt) VALUES ('supportEmail','jagoai.business@gmail.com', now()) ON CONFLICT (skey) DO UPDATE SET svalue=EXCLUDED.svalue`
2. **`server/routes/support.routes.ts`:** fallback `'admin.jagoaischool@gmail.com'` → `'jagoai.business@gmail.com'` (2× — config route + email send)
3. **`server/routes/authReset.routes.ts`:** same fallback change (support request email)
4. **`src/learner/pages/support/Support.tsx`:** default state email → `jagoai.business@gmail.com`
5. **`src/admin/pages/Settings.tsx`:** default state → `jagoai.business@gmail.com`
6. `mailto:` link uses config → no other change.

---

#### L3. No unprofessional icons / design-system palette / not too much color
**Root cause:** `support.badge` contains 🎧 emoji in admin.json (both locales); learner channel cards use 4 different rainbow gradients (emerald / sky / amber + brand) which reads as "too much color".
**Fix (keep the existing Material `Symbol` icons — they are professional):**
1. **Locales:** strip the emoji from `support.badge` in `id/admin.json` + `en/admin.json` (🎧 removed). *(A scan found ~10 other emojis in admin.json badges — those are other pages, out of scope, but the support one must go.)*
2. **`src/learner/pages/support/Support.tsx` — unify channel-card treatment:**
   - Replace the 4 distinct gradient icon tiles (`from-emerald-500`, `from-sky-500`, `from-amber-500`, `from-brand`) with a **single consistent brand treatment**: `bg-brand/10 text-brand` tiles (or one gradient only, `from-brand to-[#250bc4]`) for all four cards.
   - Replace per-card hover border colors (`hover:border-emerald-500/50`, `hover:border-sky-500/50`, `hover:border-amber-400/60`) with a shared `hover:border-brand/60`.
   - Keep **semantic color only where it means something**: status badges (rose=open, amber=in-progress, emerald=resolved), URGENT badge (rose), and the green "online" dot on WhatsApp. Everything decorative becomes brand/slate neutral.
   - Buttons: unify to brand (`bg-brand`) instead of emerald/sky/amber full-color buttons; keep small colored accents (icons) where needed.
3. **Result:** one accent color (brand blue) + neutral slate, with semantic colors reserved for status — matches the `index.css` design system (`--color-brand: #1800ad`).

---

#### L4. Ticket must have its own unique number/ID
**Root cause:** tickets DO have a unique `id` (`genId()` = timestamp+seq), but the number is never surfaced to users, so they can't reference it.
**Fix (display-only, keep `genId()` as PK):**
1. **`server/routes/support.routes.ts`:**
   - In `POST /api/support` response, return the full object: `{ success: true, id, ticketNo }` where `ticketNo = 'JGS-' + id` (unique, references the real id). *(Optionally derive short display `#JGS-XXXXXX` from last 6 digits — but full id is collision-free; keep full id.)*
   - In `GET /api/support` and `GET /api/support/all`, map each row to include `ticketNo: 'JGS-' + row.id`.
2. **Learner UI (`Support.tsx`):**
   - Show `ticketNo` as a mono badge on each ticket card in "Tiket Saya" (`#JGS-…`).
   - Include it in the success toast after submission: `Tiket #JGS-… berhasil dikirim`.
   - Include it in the ticket detail view.
3. **Admin UI (`admin/pages/Support.tsx`):**
   - Add a "No. Tiket" column (or prepend to the subject cell) showing `#JGS-…`.
   - Show it in the reply modal header.
4. **Notifications:** prepend ticket number (`#JGS-…`) to notification messages so users can identify the ticket.
5. **i18n keys:** `learner:support.ticketNo` / `admin:support.table.ticketNo` labels.

---

#### L5. Fix UI — not responsive on some monitors, widgets overlap / can't be pressed
**Root cause:** page uses fixed `w-[90%]` containers (`renderNewTicket`, `renderMyTickets`), `md:p-8` paddings, and grids that don't shrink on narrow viewports; the "full of widgets" feel comes from 4 channel cards + FAQ + sidebar stacking at once.
**Fix in `src/learner/pages/support/Support.tsx` (+ shared banner if needed):**
1. Replace `w-[90%] mx-auto` → `w-full max-w-5xl mx-auto px-3 sm:px-6` (fluid, never overflows).
2. Channel grid: `grid-cols-1 sm:grid-cols-2 gap-4 md:gap-6`; cards get `min-w-0`, `p-5 sm:p-6 md:p-8`, and `w-full` buttons with adequate hit area (`py-3`).
3. FAQ + sidebar row: keep `lg:grid-cols-12` but add `min-w-0` to children; FAQ buttons already full-width.
4. Badge rows (`flex flex-wrap gap-2`) already wrap — verify no `whitespace-nowrap` on long text; add `break-all` for the email display (already has it).
5. Add `overflow-x-hidden` to the root wrapper.
6. Success toast: currently `max-w-md w-[90vw]` — fine, but ensure `px-4` and wrapping text (`leading-relaxed`).
7. Verify the ticker/`PageHeaderBanner` component doesn't force a min-width (check `PageHeaderBanner.tsx`; fix if it does).

---

### 🟠 ADMIN PAGE

---

#### A1. Filtering — from urgent to normal (priority filter)
**Root cause:** admin desk only filters by status + category; no priority filter.
**Fix in `src/admin/pages/Support.tsx`:**
1. Add state `const [priorityFilter, setPriorityFilter] = useState('all')`.
2. Add a **Priority filter dropdown** next to the category dropdown: `Semua Prioritas / Urgent / Normal`.
3. Extend `filtered` logic: `if (priorityFilter !== 'all' && t.priority !== priorityFilter) return false;`.
4. Optionally sort: URGENT tickets first within the current status view (`[...filtered].sort(a => a.priority === 'URGENT' ? -1 : 1)`).
5. **i18n keys (id + en):** `support.filters.allPriorities`, `support.filters.priorityUrgent`, `support.filters.priorityNormal` (reuse existing `priorityUrgent`/`priorityNormal` where sensible).

---

#### A2. Delete button — only for resolved complaints
**Root cause:** no delete exists at all.
**Fix:**
1. **Backend — `server/routes/support.routes.ts`:** add
   ```
   router.delete('/api/support/:id', async (req, res) => {
     const { id } = req.params;
     // guard: only allow deleting tickets that are already RESOLVED
     const [existing]: any = await pool.query('SELECT * FROM support_tickets WHERE id = ?', [id]);
     if (!existing[0]) return res.status(404).json({ error: 'Tiket tidak ditemukan.' });
     if (existing[0].status !== 'RESOLVED') return res.status(400).json({ error: 'Hanya tiket selesai yang dapat dihapus.' });
     await pool.query('DELETE FROM support_tickets WHERE id = ?', [id]);
     res.json({ success: true });
   });
   ```
2. **RBAC — `server/middleware/authorize.ts`:** add
   ```
   { methods: ['DELETE'], test: /^\/api\/support\/[^/]+$/, roles: ['admin'] },
   ```
   (next to the existing PUT rule, line ~112).
3. **Frontend — `src/admin/pages/Support.tsx`:**
   - Import `useNotification` (already used pattern in Events.tsx): `const { showToast, confirm } = useNotification();`
   - Add a **Delete button** (rose/red `delete` icon) in the action column, rendered **only when `t2.status === 'RESOLVED'`** (mirror of the resolve/reopen toggle pattern).
   - On click → `await confirm({ title, message, type: 'danger', confirmLabel, cancelLabel })` → `DELETE /api/support/:id` → toast success/failure → `fetchTickets()`.
   - **i18n keys (id + en):** `support.delete`, `support.deleteTitle`, `support.deleteConfirmMessage`, `support.deleteSuccess`, `support.deleteFailed`, `support.modal.deleteTitle`, `support.modal.deleteMessage`.

---

#### A3. Fix UI — not responsive on some monitors
**Root cause:** admin desk is dense: hero + filter pills + category select + KPI tiles + 7-column table in one viewport.
**Fix in `src/admin/pages/Support.tsx`:**
1. Hero/filter row: allow full wrap (`flex-wrap`) — the pills container already wraps; make the category+priority selects stack under the pills on narrow widths (`flex-col lg:flex-row items-stretch lg:items-center`).
2. KPI grid: `grid-cols-1 sm:grid-cols-3` (currently `md:grid-cols-3` — add `sm:` so 1-col doesn't collapse weirdly mid-width).
3. Table: keep `overflow-x-auto` wrapper (already present) + add `min-w-[900px]` on `<table>` so columns don't crush; the horizontal scroll is acceptable and expected.
4. Action column: keep buttons icon-first with `title` tooltips; ensure they don't shrink below touch size (`p-2`).
5. Reply modal: add `max-h-[90vh] overflow-y-auto` to the modal card so long tickets scroll instead of overflowing the viewport.
6. `whitespace-nowrap` only on the date + ticketNo columns; subject/message get `line-clamp-1` (already there).

---

#### A4. Every admin action seeds a notification to the user
**Root cause:** today only `reply` writes a notification. Status changes (IN_PROGRESS / RESOLVED / reopen) and delete are silent.
**Fix in `server/routes/support.routes.ts` `PUT /api/support/:id`:**
1. After each `status` change, insert a notification to the ticket owner (reuse the existing reply-notification pattern; guard with try/catch):
   - **IN_PROGRESS** → `Tiket #JGS-… sedang diproses tim kami.`
   - **RESOLVED** → `Tiket #JGS-… telah diselesaikan. Terima kasih atas laporan Anda.`
   - **OPEN (reopen)** → `Tiket #JGS-… dibuka kembali untuk penanganan lebih lanjut.`
   - **reply** → keep existing + prepend `#JGS-…`.
2. **`DELETE /api/support/:id`** → notify owner: `Tiket #JGS-… telah dihapus oleh admin.` (before deleting the row).
3. Notification insert helper: small local function `notifyUser(userId, title, message)` to avoid 4 duplicated try/catch blocks.
4. **i18n:** notification strings are backend-side and currently hardcoded Indonesian (existing pattern). Keep them consistent with the existing hardcoded backend strings (`'Balasan untuk tiket Anda'`). *(No locale change needed — matches current convention.)*

---

## 3. Files to modify (summary)

| # | File | Change |
|:--|:---|:---|
| 1 | `server/routes/support.routes.ts` | WA/email fallbacks, `ticketNo` in responses, `DELETE` endpoint, status-change notifications, notify helper |
| 2 | `server/routes/authReset.routes.ts` | supportEmail fallback |
| 3 | `server/middleware/authorize.ts` | `DELETE /api/support/:id` → admin rule |
| 4 | `src/learner/pages/support/Support.tsx` | defaults, palette unification, ticketNo display, responsive fixes, toast with ticketNo |
| 5 | `src/admin/pages/Support.tsx` | priority filter, delete button + confirm, responsive fixes, ticketNo column |
| 6 | `src/admin/pages/Settings.tsx` | WA + email defaults/placeholders |
| 7 | `src/locales/id/admin.json` | remove 🎧, add new keys |
| 8 | `src/locales/en/admin.json` | remove 🎧, add new keys |
| 9 | `src/locales/id/learner.json` | add `ticketNo` keys (+ palette-related if any) |
| 10 | `src/locales/en/learner.json` | same |
| 11 | DB `app_settings` | update `supportWhatsApp`, insert `supportEmail` |

---

## 4. Validation recipe (after implementation)

1. **Typecheck/lint:** `npm run lint` → confirm 0 new errors in the 6 modified source files.
2. **DB verify:** `SELECT skey, svalue FROM app_settings` → both rows correct.
3. **API E2E (curl, seeded → verified → cleaned):**
   - `GET /api/support/config` → whatsapp `6282115190863`, email `jagoai.business@gmail.com`.
   - Learner creates ticket → response includes `ticketNo`.
   - Admin `GET /api/support/all` → rows include `ticketNo`.
   - Admin `PUT` IN_PROGRESS / RESOLVED / reopen → check `notifications` rows created for owner (1 per action).
   - Admin `DELETE` on OPEN ticket → `400`; on RESOLVED ticket → `200` + row gone + notification written.
   - Learner `DELETE /api/support/:id` → `403` (RBAC).
   - Learner `PUT /api/support/:id` → `403` (regression check).
4. **i18n:** verify all new keys exist in id + en (both admin + learner); no raw keys.
5. **Vite smoke:** request `/src/learner/pages/support/Support.tsx` + `/src/admin/pages/Support.tsx` via `localhost:3000` → transform without errors.
6. **Browser (best effort):** Support Hub renders; channel cards uniform brand palette; WhatsApp shows `+62-821-1519-0863`; FAQ accordion works; admin desk filter + delete visible only on resolved.
7. **Cleanup:** delete all test tickets/notifications; confirm tables back to baseline.

---

## 5. Out of scope / notes

- Emojis found in **other** admin.json badges (users/schools/taxonomy/finance/etc.) and learner.json strings are **not** part of this complaint — flag to Darren for a future polish pass if wanted.
- Backend notification strings remain hardcoded Indonesian (existing convention — the learner support strings are also ID-first). Can be localized in a future pass if required.
- No DB schema changes, no migrations — only `app_settings` row updates.

---

## 6. Suggested execution order

1. DB rows + backend (routes, RBAC, notifications, DELETE, ticketNo) — all API-verifiable.
2. i18n keys (both locales, both apps).
3. Learner UI (defaults → palette → ticketNo → responsive).
4. Admin UI (priority filter → delete button → responsive).
5. Validation recipe §4 → fix findings → final QA summary.

---

## ✅ 7. Implementation report (2026-08-03)

All 9 issues were implemented exactly as planned, plus 4 review-driven refinements from `code-reviewer-deepseek-flash`.

### Delivered changes

| # | File | What changed |
|:--|:---|:---|
| 1 | `server/routes/support.routes.ts` | `ticketNo = 'JGS-' + id` helper; WA/email fallbacks → `6282115190863` / `jagoai.business@gmail.com`; POST returns `{ id, ticketNo }`; GET own/all map rows to include `ticketNo`; **DELETE `/api/support/:id`** with 404 + RESOLVED-only 400 guard + owner notification; **PUT now seeds notifications on IN_PROGRESS / RESOLVED / OPEN(reopen) / reply** (deduped: skips IN_PROGRESS notification when a reply is sent in the same call); PUT gained a 404 guard |
| 2 | `server/routes/authReset.routes.ts` | `supportEmail` fallback → `jagoai.business@gmail.com` |
| 3 | `server/middleware/authorize.ts` | `PUT + DELETE /api/support/:id` → admin-only (combined rule; DELETE covered by fall-through first-match) |
| 4 | `src/learner/pages/support/Support.tsx` | defaults updated; **brand-palette unification** of the 4 channel cards (single `from-brand to-[#250bc4]` tile, `hover:border-brand/60`, brand buttons); `formatWaDisplay` renders `+62-821-1519-0863`; `ticketNo` badge on "Tiket Saya" cards; success toast includes `ticketNo`; responsive fixes (`w-[90%]` → `w-full max-w-4xl`, `min-w-0`, `flex-wrap`, `break-all`) |
| 5 | `src/admin/pages/Support.tsx` | **Priority filter** dropdown (Semua/URGENT/NORMAL); **dedicated "No. Tiket" column**; **Delete button shown only when RESOLVED** + `confirm()` danger dialog + toast feedback; responsive fixes (filter row `w-full lg:w-auto`, pills `flex-wrap`, KPI grid) |
| 6 | `src/admin/pages/Settings.tsx` | WA/email defaults + placeholder → new values |
| 7–10 | `id/en/admin.json` + `id/en/learner.json` | 🎧 emoji removed from `support.badge`; new keys: `filters.allPriorities`, `table.ticketNumber`, `delete`, `deleteTitle`, `deleteConfirmTitle`, `deleteConfirmMessage`, `deleteSuccess`, `deleteFailed`, `learner.support.ticketNoLabel` |
| 11 | DB `app_settings` | `supportWhatsApp=6282115190863` (updated), `supportEmail=jagoai.business@gmail.com` (inserted) |

### Review refinements applied (post-review)
1. Dedicated ticket-number column in admin table (uses `table.ticketNumber` key — no dead key).
2. Removed the dead `deleteOnlyResolved` i18n key (guard is UI-hidden; backend returns the hardcoded ID message by convention).
3. Deduped double notification when reply + status sent together.
4. PUT 404 guard + learner success toast now shows `#JGS-…`.

### Validation results

| Check | Result |
|:---|:---|
| `tsc --noEmit` (changed files) | ✅ 0 errors (96 pre-existing in `community/`, unchanged) |
| E2E script `qa_fix_e2e.sh` (moved to this folder) | ✅ **14/14 pass** — config values, ticketNo in POST/GET/all, DELETE guard (400 OPEN / 200 RESOLVED), notifications seeded for IN_PROGRESS/RESOLVED/reply/delete (verified in DB), learner DELETE → 403 |
| i18n coverage (id + en, admin + learner) | ✅ no missing keys |
| Vite module smoke (3 modules) | ✅ 0 transform errors |
| QA data cleanup | ✅ 0 test tickets / 0 test notifications left |

### Out of scope (unchanged)
- Emojis in other pages' badges (users/schools/finance/etc.) — flagged for a future polish pass.
- Backend notification strings stay hardcoded Indonesian (existing convention).
