# 🧪 Mentoring Module — Manual UI Test Cases (Learner & Tentor) — 2026-08-06

> **Purpose:** Complete manual test script for QA to test the **entire mentoring module** from the **learner page** and **tentor page** (UI level), as detailed as possible.
> **How to use:** Go through each section in order. Tick ✅ PASS / ❌ FAIL / ⚠️ MINOR next to every case. For any FAIL, write the actual behavior + browser console error + timestamp.
> **Scope:** Learner page (`Mentoring` catalog → `MentorDetail` → booking → payment → history → rating) and Tentor page (`schedule` dashboard → approve/decline/complete → `calendar` → block days → availability). Admin tab is out of scope here (see `2026-08-06-admin-mentoring-tab-audit.md`).
> **Companion files:** `mentoring_test_cases_2026-08-06.md` (API-level cases TC-01..19) · `mentoring_qa_report_2026-08-06-green.md` (last 59/59 green baseline) · `Testing Mentoring Module Manually.txt` (original UX requirements).

---

## 0. Preconditions

### 0.1 Environment
- [ ] Frontend dev server up: `http://localhost:3000` (Vite)
- [ ] API server up: `http://localhost:3005` — **restart it first** to reset the in-memory rate bucket:
  ```bash
  cd "D:\1. ASET JAGOAI\2. VIBE CODED\jagoaischool"
  netstat -ano | grep ':3005' | grep LISTEN     # find PID
  taskkill //F //PID <PID>
  nohup npx tsx server/index.ts > /tmp/jagoai-api.log 2>&1 &
  sleep 14 && curl -s -o /dev/null -w '%{http_code}\n' http://localhost:3005/api/mentors   # expect 401 (healthy)
  ```
- [ ] Postgres up: `docker ps | grep jagoai_postgres` (0.0.0.0:5434->5432)
- [ ] Rate limits cleared (avoid mysterious 429/401s):
  ```bash
  docker exec jagoai_postgres psql -U jagoai -d jago_ai_school -c "DELETE FROM rate_limits"
  ```

### 0.2 Test accounts

| Role | Email / Password | Notes |
|:--|:--|:--|
| Learner | `budi.s@email.com` / `password123` | id 1 |
| Tentor | `mentor.andi@jagoai.com` / `password123` | name "Mentor Andi", id `tentor1` |
| Admin (only if needed) | `alex@jagoai.com` / `jagoai_dev_admin_2026` | (or the value of `ADMIN_PASSWORD` in `.env`) |

> Use **two separate browsers / incognito windows** (one logged in as learner, one as tentor) so you can test the cross-role lifecycle side-by-side.

### 0.3 Calendar rule to remember
- Booking window = **today .. today+14 days only**. For tests pick dates like `D+2` (2 days ahead) and `D+3`.
- Tentor calendar shows **this week + next week only** (2-week window).
- Compute dates: `D2=$(date -d "+2 days" +%F)`, `D3=$(date -d "+3 days" +%F)` (bash) — or just pick any day within the next 2 weeks in the UI.

---

## PART A — LEARNER PAGE

### A1. Mentoring Catalog (tab "Mentoring" / route `mentoring`)

| # | Test case | Steps | Expected result | Result |
|:--|:--|:--|:--|:--|
| A1.1 | Page loads | Navigate to learner → **Mentoring** tab | Hero banner "Jelajahi Mentor AI Profesional" + mentor card grid renders (no blank page, no console error) | |
| A1.2 | Mentor card content | Inspect any mentor card | Avatar picture, name, "Mentor AI JagoAI Academy" title, rating badge `★ x.x (n)`, expertise tags, and fee (`Rp ...` or "Gratis") all visible | |
| A1.3 | Card interactivity | Hover a card | Card lifts (`whileHover` y:-4), border turns brand color; click navigates to mentor detail | |
| A1.4 | Search by name | Type part of a mentor's name in the search box | Only matching mentor(s) remain; clearing restores all | |
| A1.5 | Search by expertise | Type an expertise keyword (e.g. `LLM`, `Vision`, `NLP`) | Mentors whose tags match appear | |
| A1.6 | Sort — rating | Sort dropdown → **Rating Tertinggi** | List reorders, highest rating first | |
| A1.7 | Sort — sessions | Sort → **Sesi Terbanyak** | List reorders, most sessions first | |
| A1.8 | Sort — fee | Sort → **Harga Terendah** | List reorders, lowest fee first | |
| A1.9 | Price filter | Set Min `100000` / Max `200000` | Only mentors within range remain; out-of-range hidden | |
| A1.10 | Specialty filter pills | Click each pill (`All`, `Generative AI`, `Computer Vision`, per-tag pills auto-generated from data) | Grid filters to mentors with that tag; active pill is brand-colored | |
| A1.11 | Pagination | With >9 mentors (or lower the filter to >9), use page numbers + ←/→ arrows | 9 cards per page; page number resets to 1 when filters change; disabled state on first/last page | |
| A1.12 | Empty state | Search gibberish e.g. `zzzz` | "Tidak ada mentor ditemukan" empty state with icon (no crash) | |
| A1.13 | No next slot | Find a mentor without availability | Card shows total sessions count instead of slot time | |
| A1.14 | Session fee from slots | Note the fee on catalog card vs detail page | Card fee matches detail fee (from mentor's slot `sessionFee`) | |

### A2. Mentor Detail Page

| # | Test case | Steps | Expected result | Result |
|:--|:--|:--|:--|:--|
| A2.1 | Open detail | Click any mentor card | Detail page: **breadcrumb ← Kembali ke Mentoring**, profile card (left, ~7 cols), calendar card, booking form (right, sticky) | |
| A2.2 | Profile content | Inspect profile card | Avatar, rating + (n ulasan), name + verified ✓, title, bio, expertise tags, and 3 stat cards: **Sesi / Rating / Biaya** | |
| A2.3 | Back navigation | Click "← Kembali ke Mentoring" | Returns to catalog | |
| A2.4 | Detail renders w/o crash | Hard-refresh the detail page (Ctrl+Shift+R) | No "Cannot read properties of undefined (reading 'match')" crash in `LearnerMentorCalendar` (this was a fixed bug — verify no regression) | |

### A3. Calendar & Slot Selection (learner view)

| # | Test case | Steps | Expected result | Result |
|:--|:--|:--|:--|:--|
| A3.1 | Calendar renders | View the calendar card under the profile | Month grid renders with days; today + upcoming dates selectable | |
| A3.2 | Blocked days shown | (Tentor must have blocked a day first — see B7) Switch to the tentor browser, block a day inside the window, then refresh learner detail | That day appears blocked/unavailable on the learner calendar | |
| A3.3 | Slot click fills form | Click an available time slot on the calendar | Booking form's **date + hour + minute** populate automatically from the clicked slot | |
| A3.4 | Blocked slot cannot book | Click a blocked time on the calendar, then submit | "Waktu Tidak Tersedia" (BLOCKED_TIME) error shown, **no request sent** | |
| A3.5 | Live blocked-sync | While the learner detail page is open, block a time on the tentor side (within 30s window) | Learner page auto-refreshes (30s poll) and the slot becomes blocked / not bookable | |
| A3.6 | Preset slots | Pick a date that matches the mentor's availability day | "Slot Tersedia" chips appear (e.g. `09:00 - 10:00`); clicking a chip fills hour/minute/duration | |
| A3.7 | Past sessions stay blocked | (Mentor already completed a session on a date) Inspect that date | Completed session's slot is not offered for new booking | |

### A4. Booking Form

| # | Test case | Steps | Expected result | Result |
|:--|:--|:--|:--|:--|
| A4.1 | Date min/max | Open the date picker | Past dates **not selectable** (min = today); dates beyond today+14 **not selectable** (max = +14d) | |
| A4.2 | Hour options | Open Jam dropdown | Options 08:00 → 21:00 | |
| A4.3 | Minute options | Open Menit dropdown | 00 / 15 / 30 / 45 | |
| A4.4 | Duration options | Open Durasi dropdown | 30m / 45m / 1j / 1.5j / 2j | |
| A4.5 | Selected-time preview | Set hour 09, minute 30, duration 1j | Preview shows `09:30 - 10:30 · 1 jam` | |
| A4.6 | Topic presets | Open Fokus Topik dropdown | 6 presets + **"Topik Lainnya (tulis sendiri)"** | |
| A4.7 | Other → free text | Select "Topik Lainnya (tulis sendiri)" | Free-text input appears and is **required** | |
| A4.8 | Required validation | Try submitting with empty date/hour/topic/details | Browser blocks submission (required fields) — no API call | |
| A4.9 | Booking duration vs blocked time | Choose a duration that would overlap a blocked range | Booking rejected with BLOCKED_TIME (client-side or server-side); error card "Waktu Tidak Tersedia" | |
| A4.10 | Submit success | Fill valid form and submit | **"Booking Berhasil!"** success page with mentor/date/time/topic/fee summary + amber box **"Menunggu Konfirmasi Tentor"** (incl. note: auto-cancel if not approved in 3 days) — **NOT** a payment screen | |
| A4.11 | Back from success | Click "← Kembali ke Beranda" on success page | Returns to catalog | |

### A5. Booking Lifecycle — Happy Path (cross-role; tentor browser needed)

| # | Test case | Steps | Expected result | Result |
|:--|:--|:--|:--|:--|
| A5.1 | Booking lands in tentor list | Learner books (A4.10) → open **tentor** browser → schedule tab | New **PENDING** card (amber left border) with learner name, order id `#ORD-...`, topic, message quote, date/time, honorarium `Rp 150.000` | |
| A5.2 | Tentor approves | Tentor clicks **Approve** | Card turns APPROVED (brand border); toast "sesi disetujui"; **meeting link auto-generated** (`https://meet.google.com/...`) | |
| A5.3 | Learner gets approval notification | Switch to learner browser → bell icon | Notification "Update Sesi Mentoring" incl. meeting link | |
| A5.4 | Learner sees "Menunggu Pembayaran" banner | Learner → Mentoring tab | Amber banner **"Sesi Disetujui — Menunggu Pembayaran"** with mentor, date/time, `Rp 150.000`, **Bayar Sekarang** button | |
| A5.5 | Payment QR screen | Click **Bayar Sekarang** | Payment screen: order summary (left), **QR code** (right) + ref `MENT-...`, total Rp 150.000 | |
| A5.6 | Confirm payment | Click **Konfirmasi Pembayaran** | Success screen with **No. Pesanan `#ORD-...`**; session removed from the unpaid banner | |
| A5.7 | Tentor sees payment | Switch to tentor → refresh | Toast/notification "Pembayaran Diterima"; session still APPROVED with link | |
| A5.8 | Tentor edits meeting link | In the APPROVED card, edit the link input → Save | Link saved; "Meeting link updated" toast | |
| A5.9 | Learner sees link | Learner → history (route `riwayat-transaksi`) → detail of the session | **Link Meeting** shown (green box) and clickable | |
| A5.10 | Tentor completes | Tentor clicks **Tandai Selesai** (mark complete) | Card turns COMPLETED (emerald border); learner gets "Beri Rating" notification | |
| A5.11 | Learner rates | Learner → history → Detail on COMPLETED session | Star selector + feedback textarea appear → pick 5★ + feedback → **Kirim Rating** | |
| A5.12 | Rating saved | Reopen the detail | Shows "Rating Anda ★★★★★" + your feedback (no longer editable) | |
| A5.13 | Tentor sees rating | Switch to tentor → open that session's detail | Amber **"Rating Siswa"** box with stars + feedback | |
| A5.14 | Mentor notes | (Optional) Tentor enters a note on the completed session, learner clicks **Lihat Catatan Mentor** | Note text displays | |

### A6. History Page (route `riwayat-transaksi` / ConsultationHistory)

| # | Test case | Steps | Expected result | Result |
|:--|:--|:--|:--|:--|
| A6.1 | List renders | Learner → "Riwayat Konsultasi" | Table with Mentor (+price), Topik, Tanggal, Status badge, **Detail** action | |
| A6.2 | Status badges | Check sessions of each status | Badges: Menunggu (amber) / Disetujui (green) / Selesai (grey) / Ditolak (rose) / Dibatalkan (rose) | |
| A6.3 | Search | Type a mentor name or topic | Only matching rows remain | |
| A6.4 | Status filter pills | Click Semua / Menunggu / Disetujui / Selesai | List filters correctly | |
| A6.5 | Detail modal fields | Open Detail on an APPROVED paid session | Shows mentor, topic, description, date, time, duration, price, status, meeting link | |
| A6.6 | Cancel reason display | Open Detail on a CANCELLED or DECLINED session | Rose box "Alasan Pembatalan" shows stored reason | |
| A6.7 | Modal close | Click ✕ or outside the modal | Modal closes | |

### A7. Learner Cancellation (+ Refund)

| # | Test case | Steps | Expected result | Result |
|:--|:--|:--|:--|:--|
| A7.1 | Cancel a SCHEDULED/APPROVED session | Learner cancels a session (via the API `PUT /api/consultations/:id/cancel` with reason, or via UI if a cancel control exists) | Status becomes **Dibatalkan**; learner gets "Sesi Dibatalkan" notification | |
| A7.2 | 80% refund created | Verify DB (Part D) | `transactions` has a `REFUND` row = 80% of fee (e.g. Rp 120.000 of 150.000) with status COMPLETED; "Refund Diproses" notification | |
| A7.3 | Re-cancel rejected | Cancel the same session again | **409** "sudah dibatalkan" (no duplicate refund) | |

### A8. Negative / Edge Cases (learner)

| # | Test case | Steps | Expected result | Result |
|:--|:--|:--|:--|:--|
| A8.1 | Book a past date | Attempt booking with a date before today | Date picker prevents it (min = today) | |
| A8.2 | Book beyond +14d | Attempt booking +15 days | Date picker prevents it (max = today+14) | |
| A8.3 | Double-book same slot | Book slot X, then book **same** date+time again | **"Slot Tidak Tersedia"** (SLOT_CONFLICT) amber error — no second booking | |
| A8.4 | Book a blocked time | Book a time the tentor blocked | "Waktu Tidak Tersedia" (BLOCKED_TIME) error — no request sent | |
| A8.5 | Rate non-completed session | Attempt to rate a session that isn't COMPLETED | API returns **409** (UI only offers rating on COMPLETED) | |
| A8.6 | Double rating | Rate a COMPLETED session twice | Second attempt **409** "Sesi ini sudah dirating." | |
| A8.7 | Not logged in | Open `/mentoring` logged out | Redirected to login (auth-required APIs return 401) | |

---

## PART B — TENTOR PAGE

### B1. Schedule Dashboard (tab "Jadwal"/schedule)

| # | Test case | Steps | Expected result | Result |
|:--|:--|:--|:--|:--|
| B1.1 | Dashboard renders | Tentor login → schedule tab | Hero + metric cards + session list; no crash | |
| B1.2 | Metrics accuracy | Compare metric card numbers vs the visible list | **Menunggu / Aktif / Selesai** counts match the filtered lists; **Honor Terkumpul** = sum of COMPLETED honoraria; **potensi honor** = sum of non-terminal sessions | |
| B1.3 | Rating metric | With a rated session present | Avg rating + review count shown from real `studentRating` (not fake 5★) | |
| B1.4 | Filter pills | Click Semua / Menunggu / Disetujui / Selesai | List filters; pill shows live count; empty state "Belum ada sesi" when none | |

### B2. Session Cards

| # | Test case | Steps | Expected result | Result |
|:--|:--|:--|:--|:--|
| B2.1 | PENDING card | Fresh booking visible | Amber card, left amber strip, learner avatar/initial, order `#ORD-...`, fee box `Rp 150.000` + duration, topic, quoted message, date/time chip | |
| B2.2 | Card actions by status | PENDING / APPROVED / COMPLETED / DECLINED+CANCELLED | PENDING: **Tolak** + **Setujui**; APPROVED: **Hubungi WA**, **Mulai Zoom**, **Tandai Selesai**, meeting-link editor; COMPLETED: emerald, no actions; DECLINED/CANCELLED: red strip | |
| B2.3 | Detail view | Click a card (view detail) | SessionDetailPage: student hero, badge, status, order id, fee, session info grid (date/time/duration/fee), student message | |
| B2.4 | Back from detail | Click "← Kembali" | Returns to list (refreshed) | |

### B3. Approve / Decline

| # | Test case | Steps | Expected result | Result |
|:--|:--|:--|:--|:--|
| B3.1 | Approve happy path | Approve a PENDING session | Toast success; card → APPROVED; meeting link auto-created; learner notified | |
| B3.2 | Decline with reason | Decline → modal → type reason "Jadwal bentrok" → confirm | Card → DECLINED (red); reason stored & visible on learner detail; learner gets "Sesi Ditolak" notification | |
| B3.3 | Decline without reason | Decline → confirm empty reason | Defaults to generic reason ("Ditolak oleh tentor") — still works, no crash | |
| B3.4 | Approve guard | (Tentor A tries to change Tentor B's session — only possible via API) | Server returns **403** for non-owner; admin allowed | |

### B4. Meeting Link

| # | Test case | Steps | Expected result | Result |
|:--|:--|:--|:--|:--|
| B4.1 | Auto-generated on approve | Approve a session | `meetingLink` = `https://meet.google.com/...` in the card input | |
| B4.2 | Edit + save (card) | Change link in the card input → Save | "Meeting link updated" toast; learner sees the new link | |
| B4.3 | Edit + save (detail) | Open detail → edit link input → **Simpan** | Link persists after back/refresh | |
| B4.4 | Join link in calendar | Approved session shown on calendar (see B6) | "Join Meet" link in the session cell opens the meeting URL in a new tab | |

### B5. Mark Complete

| # | Test case | Steps | Expected result | Result |
|:--|:--|:--|:--|:--|
| B5.1 | Complete from card | Click **Tandai Selesai** on APPROVED | Toast; card → COMPLETED; learner gets rating-reminder notification | |
| B5.2 | Complete from detail | Detail → **Tandai Selesai** | Same as B5.1; status badge updates in detail | |
| B5.3 | Post-complete rating visible | After learner rates, open detail | "Rating Siswa" box with stars + feedback (only when rated) | |

### B6. Calendar (tab "Kalender") — 2-Week Window

| # | Test case | Steps | Expected result | Result |
|:--|:--|:--|:--|:--|
| B6.1 | Open calendar | "Atur ketersediaan slot" button on schedule tab | **Navigates to the Kalender tab** (not a blank page — this was a fixed bug) | |
| B6.2 | 2-week limit | Check prev/next arrows | Shows current week + next week only; **prev arrow disabled on week 0**, **next arrow disabled on week 2** | |
| B6.3 | Today highlight | Inspect the header | Today's date highlighted (brand color) | |
| B6.4 | Sessions on grid | Approved/SCHEDULED sessions visible | Indigo cells on the right date+hour with topic, student name, Join Meet link; clicking opens the session detail (schedule tab) | |
| B6.5 | Past cells locked | Inspect a past day/hour | Dimmed, not clickable (no + Blokir) | |
| B6.6 | Legend | Check footer | Legend explains indigo (session) vs red (blocked) | |

### B7. Block Days CRUD (from calendar grid)

| # | Test case | Steps | Expected result | Result |
|:--|:--|:--|:--|:--|
| B7.1 | Create block (click empty cell) | Click an empty future cell → inline editor appears | Date prefilled with the **clicked day** (must match exactly the cell you clicked), start/end times prefilled for that hour, reason field, **Simpan** | |
| B7.2 | Save whole-day/per-hour block | Fill reason → Simpan | Cell turns **red** with "Diblokir" + time range + reason; learner calendar shows it blocked | |
| B7.3 | Edit block | Click an existing red cell | Editor opens in **edit** mode (date/time/reason prefilled) + **Hapus Blokir** button | |
| B7.4 | Update block | Change the time range → Simpan | Block updates (delete + recreate under the hood); grid refreshes | |
| B7.5 | Delete block | Edit a red cell → **Hapus Blokir** | Cell becomes available again | |
| B7.6 | Cancel editor | Open editor → **Batal** | Editor closes, nothing saved | |
| B7.7 | Conflict warning | Block a time that already has a scheduled session | Amber warning "X sesi mentoring sudah terjadwal di waktu ini..." and the editor stays open; block is still created | |
| B7.8 | Invalid time range | Set start > end (if UI allows) | Sensible error shown; no corrupt block saved | |

### B8. Availability Modal (SetAvailabilityModal — fallback when calendar not wired)

| # | Test case | Steps | Expected result | Result |
|:--|:--|:--|:--|:--|
| B8.1 | Open modal | (If a path opens it) | Days grid, slot times grid, duration, fee, auto-accept switch, blocked-days section all render | |
| B8.2 | Save slot settings | Toggle days/times, set fee `150000`, duration 60, autoAccept off → **Simpan Pengaturan Slot** | Success toast; `GET /api/tentor/slots` reflects new slots + fee; learner preset slots update | |
| B8.3 | Auto-accept toggle | Enable autoAccept + save; then learner books an exact available slot | Session **auto-APPROVED** (no manual approval needed) | |
| B8.4 | Blocked days add (modal) | Add date + optional time + reason → Blokir | Row appears in blocked list (red chip, "sepanjang hari" if no time) | |
| B8.5 | Blocked days delete (modal) | Click ✕ on a blocked row | Row removed; toast "Blokir hari dihapus." | |

### B9. Earnings

| # | Test case | Steps | Expected result | Result |
|:--|:--|:--|:--|:--|
| B9.1 | Honor Terkumpul | After a COMPLETED paid session | **Honor Terkumpul card increases in real time** with the session's honorarium (uses real data) | |
| B9.2 | Potential earnings | With SCHEDULED/APPROVED sessions | "Potensi" figure shown separately from completed honor | |

### B10. Tentor Notifications

| # | Test case | Steps | Expected result | Result |
|:--|:--|:--|:--|:--|
| B10.1 | New request | Learner books | Notification "Permintaan Mentoring Baru" | |
| B10.2 | Meeting link made | Approve auto-generates link | "Meeting Link Dibuat" notification | |
| B10.3 | Payment received | Learner pays | "Pembayaran Diterima" notification | |
| B10.4 | New rating | Learner rates a completed session | "Rating Baru! ⭐" notification | |
| B10.5 | Session cancelled | Learner cancels | "Sesi Dibatalkan" notification | |

---

## PART C — Full End-to-End Scripted Run (use this as the smoke test)

Run this exact sequence with two browsers (L = learner, T = tentor). Every step should pass.

| Step | Actor | Action | Expected |
|:--|:--|:--|:--|
| C1 | T | Calendar → block a 1-hour slot on **D+2 10:00-11:00** with reason "QA block" | Red cell with reason |
| C2 | L | Detail page of that mentor → try booking **D+2 10:00** | "Waktu Tidak Tersedia" — rejected |
| C3 | L | Book **D+2 14:00-15:00** topic "Review Tugas Akhir / Skripsi AI", details filled | "Booking Berhasil!" — **not** payment |
| C4 | T | Schedule tab → see PENDING card → **Setujui** | APPROVED + auto meeting link + toast |
| C5 | L | Mentoring tab → amber banner → **Bayar Sekarang** → **Konfirmasi Pembayaran** | Success with `#ORD-...` |
| C6 | T | Edit meeting link → Save | Link updated + toast |
| C7 | L | History → Detail → open meeting link | Link visible + clickable |
| C8 | T | Calendar → session shows on **D+2 14:00** with Join Meet → **Tandai Selesai** (from card or detail) | COMPLETED |
| C9 | L | History → Detail → rate 5★ + feedback → Kirim | Rating saved, shows "Rating Anda" |
| C10 | T | Open that session's detail | "Rating Siswa" ★★★★★ + feedback |
| C11 | L | Book a 2nd session on **D+2 15:00** (different slot), then cancel it (API or UI) | CANCELLED + refund transaction (80%) |
| C12 | T | Schedule tab → filter checks | All statuses render correctly; metrics updated |

---

## PART D — Data Verification (optional but recommended)

> Column names in the DB are **lowercase**; the app maps them to camelCase via the column-case map. Use the lowercase names in psql.

```bash
# All learner bookings for budi
docker exec jagoai_postgres psql -U jagoai -d jago_ai_school -c \
  "SELECT id, targetname, topic, status, sessiondate, sessiontime, ispaid FROM consultations WHERE userid='1' ORDER BY createdat DESC"

# Payment + refund + mentor share for a given session
docker exec jagoai_postgres psql -U jagoai -d jago_ai_school -c \
  "SELECT category, grossamount, mentorshare, status FROM transactions WHERE referenceid='cons_...'"

# Blocked days for Mentor Andi
docker exec jagoai_postgres psql -U jagoai -d jago_ai_school -c \
  "SELECT block_date, block_start, block_end, reason FROM mentor_blocked_days WHERE mentor_name='Mentor Andi'"

# Tentor slots
docker exec jagoai_postgres psql -U jagoai -d jago_ai_school -c \
  "SELECT dayofweek, slotstart, slotend, sessionfee FROM consultation_slots WHERE mentorname='Mentor Andi'"

# Notifications created by the flow
docker exec jagoai_postgres psql -U jagoai -d jago_ai_school -c \
  "SELECT userid, title, isread FROM notifications ORDER BY createdat DESC LIMIT 15"

# API-level re-verification (optional, quick)
curl -s -b /tmp/qa_l.txt http://localhost:3005/api/users/1/consultations | head -c 400
curl -s -b /tmp/qa_t.txt http://localhost:3005/api/tentor/consultations | head -c 400
curl -s -b /tmp/qa_t.txt http://localhost:3005/api/tentor/earnings
```

---

## PART E — Cleanup & Report

### Cleanup (remove all QA data created during this run)

```bash
docker exec jagoai_postgres psql -U jagoai -d jago_ai_school -c "
  DELETE FROM consultations WHERE topic LIKE 'QA UI%' OR topic LIKE 'Review Tugas%' OR userid='1' AND topic LIKE '%Skripsi%';
  DELETE FROM transactions WHERE referenceid LIKE 'cons_qa%' OR referenceid LIKE '#ORD-cons%';
  DELETE FROM notifications WHERE title LIKE '%QA%' OR message LIKE '%QA%';
  DELETE FROM rate_limits;"
```

> ⚠️ Only delete rows **you created** — use a distinctive topic prefix (e.g. `QA UI:`) for every booking you make so cleanup is safe.

### Report format (reply to the requester)

```
MENTORING UI QA (2026-08-06)
A1.1..A8.7 : PASS=.. / FAIL=..  (list failures w/ console error)
B1.1..B10.5: PASS=.. / FAIL=..
C1..C12    : PASS=.. / FAIL=..
D verified : yes/no
DB cleaned : yes/no
```

---

## Known Gotchas (from previous QA runs)

1. **Login is DB-backed rate-limited** — many logins in a row → 429 → empty cookie jars → mysterious 401s. Fix: `DELETE FROM rate_limits` and/or restart the API.
2. **Booking rate limit** 10/15 min per ip+user — if a booking 429s, wait or clear `rate_limits`.
3. **Restart the API server after any server-route edit** (`npx tsx server/index.ts` — no watch mode).
4. **Admin password** for `alex@jagoai.com` is `jagoai_dev_admin_2026` or the value of `ADMIN_PASSWORD` in `.env`.
5. **Lowercase DB columns** — psql queries use `targetname`, `sessiondate`, `ispaid`, etc. The app's case map converts them.
6. **Calendar day-click accuracy** — the block editor must show the **exact day you clicked** (this was a fixed bug; verify C1/B7.1).
7. The learner calendar auto-refreshes every 30s — a tentor block made while the learner page is open may appear up to 30s later.

---

*Generated by Buffy on 2026-08-06 — grounded in the actual learner/tentor page code + the 59/59 green API baseline.*
