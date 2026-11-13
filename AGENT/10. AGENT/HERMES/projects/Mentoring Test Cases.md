# Mentoring Module — Vibe Test Cases
## Branch: afdikk | Last commit: aac4aed

---

## TEST ACCOUNTS

| Role | Email | Password | Notes |
|:---|:---|:---|:---|
| **Tentor** | mentor.andi@jagoai.com | password123 | ID: tentor1, name: Mentor Andi |
| **Learner** | *(use existing learner account)* | — | Or register new at /auth |
| **Admin** | *(use existing admin account)* | — | Access /admin |

---

## APPLICATION MAP

### Pages (UI)

| # | Page | Route | Role | File |
|:--|:---|:---|:---|:---|
| P1 | Mentor Browse | /learner/mentoring | learner | `src/learner/pages/mentoring/Mentoring.tsx` |
| P2 | Mentor Detail + Booking | /learner/mentoring/:id | learner | `src/learner/pages/mentoring/MentorDetail.tsx` |
| P3 | Payment Screen | (embedded in P2) | learner | `MentorDetail.tsx` (PAYMENT step) |
| P4 | Booking Success | (embedded in P2) | learner | `MentorDetail.tsx` (SUCCESS step) |
| P5 | Consultation History | /learner/consultations | learner | `src/learner/pages/consultation/ConsultationHistory.tsx` |
| P6 | Consultation Schedule | /tentor/consultations | tentor | `src/tentor/components/consultation/ConsultationSchedule.tsx` |
| P7 | Weekly Calendar | /tentor/calendar | tentor | `src/tentor/components/calendar/MentorCalendar.tsx` |
| P8 | Edit Profile | /tentor/profile | tentor | `src/tentor/components/profile/TentorEditProfile.tsx` |
| P9 | Admin Mentoring | /admin/mentoring | admin | `src/admin/pages/Mentoring.tsx` |
| P10 | Admin Mentor Approval | /admin/mentor-approval | admin | `src/admin/pages/MentorApproval.tsx` |

### Endpoints (API)

| # | Method | Path | Role | File |
|:--|:---|:---|:---|:---|
| E1 | GET | /api/mentors | PUBLIC | learner.routes.ts |
| E2 | GET | /api/mentors/:id/slots | AUTH | mentoring.routes.ts |
| E3 | POST | /api/consultations | AUTH | learnerProfile.routes.ts |
| E4 | GET | /api/users/:userId/consultations | AUTH | learnerProfile.routes.ts |
| E5 | PUT | /api/consultations/:id/cancel | AUTH (owner) | mentoring.routes.ts |
| E6 | PUT | /api/consultations/:id/rating | AUTH (owner) | mentoring.routes.ts |
| E7 | GET | /api/tentor/consultations | AUTH (tentor) | community.routes.ts |
| E8 | PUT | /api/tentor/consultations/:id/status | AUTH (tentor) | community.routes.ts |
| E9 | PUT | /api/tentor/consultations/:id/meeting-link | AUTH (tentor) | mentoring.routes.ts |
| E10 | PUT | /api/tentor/availability | AUTH (tentor) | mentoring.routes.ts |
| E11 | GET | /api/tentor/slots | AUTH (tentor) | mentoring.routes.ts |
| E12 | GET | /api/tentor/earnings | AUTH (tentor) | mentoring.routes.ts |
| E13 | GET | /api/admin/pending-mentors | ADMIN | mentoring.routes.ts |
| E14 | PUT | /api/admin/mentors/:id/approve | ADMIN | mentoring.routes.ts |

---

## TEST SCENARIOS — BY ROLE

### ROLE 1: LEARNER (peserta)

#### TC-L1: Browse Mentors (P1)
```
PATH: Login as learner → Click "Mentoring" in sidebar → P1 loads
CHECK:
□ Page loads without 404/500
□ Hero banner shows "Program Mentoring AI" (id) or "AI Mentorship Program" (en)
□ Mentor cards render in 3-column grid (desktop)
□ Each card shows: avatar, name, rating stars, expertise tags, fee, next slot
□ Empty state shows "Tidak ada mentor ditemukan" when no mentors exist
□ Skeleton loading state shows 6 pulsing cards
EDGE:
□ Search bar filters by name/expertise (type "Andi" → only Mentor Andi shows)
□ Sort dropdown: "Rating Tertinggi" / "Sesi Terbanyak" / "Harga Terendah"
□ Price filter: set min=100000, max=300000 → only cards in range
□ Expertise tag filter: click a tag → only mentors with that tag
□ Pagination: if >9 mentors, page buttons appear (← 1 2 3 →)
□ Changing filter resets to page 1
```

#### TC-L2: Mentor Detail — Form (P2)
```
PATH: Click a mentor card → P2 loads
CHECK:
□ Breadcrumb "Kembali ke Mentoring" works
□ Left panel: mentor avatar, name, verified badge, bio, expertise tags, stats (Sessions/Rating/Fee)
□ Right panel: booking form with date picker, time selectors, topic dropdown, details textarea
□ Date picker restricts to future dates (browser native)
□ Selecting a date with available slots shows "Slot Tersedia" chips
□ Clicking a preset slot fills Hr:Min:Dur automatically
□ "Waktu Dipilih" box shows selected range + duration
□ Topic dropdown has 6 options
□ "Lanjut ke Pembayaran" button disabled until date+time selected
```

#### TC-L3: Payment Screen (P3 — embedded in P2)
```
PATH: Fill form → Click "Lanjut ke Pembayaran" → Payment screen appears
CHECK:
□ Left: order summary (mentor name, date, time, total fee)
□ Right: QR placeholder area
□ If qr-placeholder.png exists → QR image shown
□ If qr-placeholder.png missing → placeholder icon + file path hint shown
□ "Batal" returns to booking form (state preserved)
□ "Konfirmasi Pembayaran" submits booking
□ Button shows "Memproses..." while submitting
□ Error message shown in red box if booking fails
```

#### TC-L4: Booking Success (P4 — embedded in P2)
```
PATH: Confirm payment → Success screen appears
CHECK:
□ Green checkmark circle
□ "Booking Berhasil!" heading
□ Recap box: mentor name, date (formatted), time (WIB), topic, fee
□ "Kembali ke Daftar Mentor" returns to P1
□ Page also accessible via "Kembali ke Mentoring" breadcrumb
```

#### TC-L5: Consultation History (P5)
```
PATH: Login as learner → Navigate to consultation history
CHECK:
□ Table shows all booked consultations with columns: Mentor, Topic, Date, Time, Status, Actions
□ Status badges show correct colors: SCHEDULED=amber, APPROVED=green, COMPLETED=blue, DECLINED=red, CANCELLED=gray
□ Clicking a row opens detail panel with: mentor notes, meeting link, rating stars
□ DECLINED sessions show tentor's decline reason
□ CANCELLED sessions show cancel reason
□ COMPLETED sessions show "Rate Now" star selector
□ Rating modal: 1-5 stars + optional feedback text
EDGE:
□ Cancel button visible for SCHEDULED/APPROVED sessions
□ Cancel requires reason input (modal)
□ After cancel → status updates to CANCELLED, refund notification appears
```

#### TC-L6: Rating Flow (C2/L2)
```
PATH: From P5 → rate a COMPLETED session
CHECK:
□ After submitting rating → "Terima Kasih!" notification created
□ Tentor gets "Rating Baru!" notification
□ Session card updates to show submitted rating
□ Cannot rate same session twice (409 error)
```

---

### ROLE 2: TENTOR (mentor)

#### TC-T1: Consultation Schedule (P6)
```
PATH: Login as tentor → Dashboard → Consultation Schedule
CHECK:
□ Page loads with filter tabs: ALL / PENDING / APPROVED / COMPLETED
□ Metrics cards at top: Total, Pending, Active, Completed
□ Each consultation card shows: student name, topic, date, time, status badge, fee
□ SCHEDULED cards: Approve + Decline buttons
□ Click Approve → status changes, meeting link generated, notifications sent
□ Click Decline → reason modal appears → reason stored + shown to learner
□ APPROVED cards: Complete button + editable meeting link field
□ Edit meeting link: click pencil/edit icon → input appears → type new URL → save
□ COMPLETED cards: read-only, shows rating if submitted
```

#### TC-T2: Weekly Calendar (P7)
```
PATH: Tentor dashboard → Calendar tab
CHECK:
□ Week view with prev/next navigation
□ APPROVED sessions shown as colored blocks (date/time/student/topic)
□ PENDING sessions NOT shown (only APPROVED per spec)
□ Calendar dates match selected week
□ Empty days show blank cells
```

#### TC-T3: Edit Profile (P8)
```
PATH: Tentor dashboard → Profile/Edit
CHECK:
□ Name, avatar (camera + file upload), bio, headline editable
□ Session fee input (number, Rp format)
□ Expertise tags shown as read-only badges with "Dikelola admin" note
□ No add/remove buttons on expertise tags
□ CV Upload section with file picker
□ CV Visibility toggle: "Publik" / "Privat" (radio or switch)
□ "Simpan" button persists to PUT /api/users/:id
```

#### TC-T4: Availability Management
```
PATH: Tentor dashboard → Set Availability (modal or page)
CHECK:
□ Select active days (Senin-Minggu checkboxes)
□ Time slots: start/end per day
□ Session duration dropdown (30/45/60/90/120 min)
□ Session fee input
□ Auto-accept toggle
□ Save → bulk replaces all existing slots
□ Slots appear on learner's Mentor Detail page (P2) for matching day
```

#### TC-T5: Earnings Dashboard (H1)
```
PATH: Tentor dashboard → Earnings section
CHECK:
□ Embedded in dashboard (not separate tab)
□ Shows: total earnings, pending payout, total sessions
□ Consult-specific earnings from consultations table
□ Display-only (no withdrawal button per spec)
```

---

### ROLE 3: ADMIN

#### TC-A1: Mentor Approval (P10)
```
PATH: Admin login → Menu → Mentor Approval
CHECK:
□ Table of PENDING_MENTOR applicants: name, email, bio, expertise, CV link, date
□ Approve button per row → confirmation prompt
□ On approve: user role changes to 'tentor', status to 'Aktif'
□ Approval email sent to applicant via sendTemplatedEmail('mentor_approved')
□ Notification "Pengajuan Mentor Disetujui" created for applicant
□ Reject button per row → opens reason modal
□ On reject: reason stored in users.rejectReason, shown in notification
□ Rejection email sent via sendTemplatedEmail('mentor_rejected')
```

#### TC-A2: Admin Mentoring Oversight (P9)
```
PATH: Admin → Mentoring (sidebar)
CHECK:
□ Revenue stats: total, scheduled, approved, completed, revenue
□ Search bar (by mentor/learner/topic)
□ Status filter tabs: ALL / SCHEDULED / APPROVED / COMPLETED / DECLINED / CANCELLED
□ Sessions table: ID, type, mentor, learner, topic, date, time, status, price
□ Read-only (no action buttons per spec J1)
□ CSV Export button (green, download icon)
□ Click CSV → downloads `mentoring-sessions-YYYY-MM-DD.csv`
□ CSV has BOM for Excel UTF-8 compatibility
□ CSV columns match table columns
```

---

## TEST SCENARIOS — END-TO-END FLOWS

### FLOW 1: Happy Path (Learner → Tentor → Complete)
```
1. Learner logs in → P1: Browse Mentors
2. Click Mentor Andi → P2: Mentor Detail
3. Pick date + time slot + topic "Debugging Model" + details → Submit
4. P3: Payment screen → QR shown → Confirm Payment
5. P4: Success screen → recap shown → Back to list
6. P5: Consultation History → new booking visible as SCHEDULED

7. Tentor logs in → P6: Consultation Schedule
8. Sees new SCHEDULED request → clicks Approve
9. Meeting link auto-generated → tentor edits it → saves
10. Status changes to APPROVED → Learner notified

11. Session day arrives → Tentor marks COMPLETED
12. Learner gets "Update Sesi Mentoring: selesai" notification
13. Learner gets "Beri Rating Sesi ⭐" reminder notification

14. Learner → P5 → clicks COMPLETED session → rates 5 stars
15. Learner gets "Terima Kasih! 🙏" notification
16. Tentor gets "Rating Baru! ⭐" notification
```

### FLOW 2: Decline Path
```
1. Learner books session
2. Tentor sees SCHEDULED → clicks Decline
3. Reason modal → types "Jadwal bentrok dengan sesi lain"
4. Status → DECLINED, reason stored in cancelReason
5. Learner → P5 → sees DECLINED status + reason "Jadwal bentrok..."
6. Learner notification: "Sesi mentoring dengan Mentor Andi ditolak"
```

### FLOW 3: Cancel + Refund Path
```
1. Learner books session (SCHEDULED)
2. Learner → P5 → clicks Cancel on that session
3. Reason modal → types "Ada keperluan mendadak"
4. Status → CANCELLED, cancelledBy=LEARNER
5. 80% refund transaction created in transactions table
6. Learner gets refund notification with amount
7. Tentor gets cancellation notification
```

### FLOW 4: Auto-Expire
```
1. Learner books session → stays SCHEDULED for 3+ days
2. Any consultation fetch triggers auto-expire query
3. Status → CANCELLED, cancelReason = "Kedaluwarsa: tidak disetujui dalam 3 hari"
4. cancelledBy = SYSTEM
5. Session disappears from active lists, appears as CANCELLED in history

6. Session APPROVED but past sessionDate without COMPLETED
7. Auto-expire triggers on next fetch
8. Status → CANCELLED, reason = "Kedaluwarsa: sesi tidak selesai tepat waktu"
```

### FLOW 5: Admin Approval
```
1. User applies as mentor via POST /api/mentors/register
2. Status → PENDING_MENTOR
3. Admin → P10 → sees new applicant
4. Admin approves → role → tentor, status → Aktif
5. Applicant receives email + notification
6. Applicant can now login as tentor → dashboard accessible

7. (Alternative) Admin rejects → reason stored
8. Applicant receives rejection email with reason
9. Applicant's rejectReason visible in users table
```

---

## EDGE CASES & NEGATIVE TESTS

| # | Scenario | Expected |
|:--|:---|:---|
| EC1 | Book slot already taken → D1 conflict | API returns 409 or slot unavailable |
| EC2 | Cancel already-cancelled session | 409 — "tidak dapat dibatalkan" |
| EC3 | Rate session that isn't COMPLETED | 409 — "Hanya sesi yang sudah selesai" |
| EC4 | Rate session already rated | 409 — "Sesi ini sudah dirating" |
| EC5 | Tentor decline without reason | Accepts empty, defaults to generic |
| EC6 | Booking without auth | 401 |
| EC7 | Admin endpoint accessed by learner | 403 |
| EC8 | Tentor endpoint accessed by learner | 403 or filtered results |
| EC9 | Meeting link edit on non-APPROVED | Should be hidden in UI; API returns data |
| EC10 | QR image missing | Fallback placeholder shown |
| EC11 | Empty mentor list | "Tidak ada mentor ditemukan" empty state |
| EC12 | Price filter with no results | Empty state shown |
| EC13 | CSV export with 0 sessions | Downloads empty CSV with headers only |
| EC14 | Double booking same slot | Conflict detection prevents (SCHEDULED/APPROVED overlap) |

---

## API TEST COMMANDS (cURL)

### Setup: get auth cookie
```bash
# Login as tentor
curl -c cookies.txt -X POST http://localhost:3005/api/auth/login \
  -H "Content-Type: application/json" \
  -d '{"email":"mentor.andi@jagoai.com","password":"password123"}'

# Use -b cookies.txt on subsequent calls
```

### Learner APIs
```bash
# E1: Browse mentors
curl -b cookies.txt http://localhost:3005/api/mentors | jq length

# E2: Get mentor slots
curl -b cookies.txt http://localhost:3005/api/mentors/tentor1/slots | jq

# E3: Book consultation
curl -b cookies.txt -X POST http://localhost:3005/api/consultations \
  -H "Content-Type: application/json" \
  -d '{"type":"MENTORSHIP","targetName":"Mentor Andi","topic":"Debugging Model","details":"Need help with PyTorch shapes","sessionDate":"2026-08-10","sessionTime":"14:00 - 15:00 WIB"}'

# E4: Get consultations
curl -b cookies.txt "http://localhost:3005/api/users/<learner_id>/consultations" | jq

# E5: Cancel session
curl -b cookies.txt -X PUT http://localhost:3005/api/consultations/<id>/cancel \
  -H "Content-Type: application/json" \
  -d '{"reason":"Jadwal berubah"}'

# E6: Rate session
curl -b cookies.txt -X PUT http://localhost:3005/api/consultations/<id>/rating \
  -H "Content-Type: application/json" \
  -d '{"stars":5,"feedback":"Sangat membantu!"}'
```

### Tentor APIs
```bash
# E7: Get consultations
curl -b cookies.txt "http://localhost:3005/api/tentor/consultations?tentorName=Mentor+Andi" | jq

# E8: Approve session
curl -b cookies.txt -X PUT http://localhost:3005/api/tentor/consultations/<id>/status \
  -H "Content-Type: application/json" \
  -d '{"status":"APPROVED"}'

# E8b: Decline with reason
curl -b cookies.txt -X PUT http://localhost:3005/api/tentor/consultations/<id>/status \
  -H "Content-Type: application/json" \
  -d '{"status":"DECLINED","reason":"Jadwal bentrok"}'

# E8c: Mark completed
curl -b cookies.txt -X PUT http://localhost:3005/api/tentor/consultations/<id>/status \
  -H "Content-Type: application/json" \
  -d '{"status":"COMPLETED"}'

# E9: Edit meeting link
curl -b cookies.txt -X PUT "http://localhost:3005/api/tentor/consultations/<id>/meeting-link" \
  -H "Content-Type: application/json" \
  -d '{"meetingLink":"https://meet.google.com/abc-defg-hij"}'

# E10: Set availability (bulk replace)
curl -b cookies.txt -X PUT http://localhost:3005/api/tentor/availability \
  -H "Content-Type: application/json" \
  -d '{"slots":[{"dayOfWeek":1,"slotStart":"09:00","slotEnd":"10:00","sessionDuration":60,"sessionFee":200000}],"autoAccept":true}'

# E12: Get earnings
curl -b cookies.txt http://localhost:3005/api/tentor/earnings | jq
```

### Admin APIs
```bash
# E13: Pending mentors
curl -b cookies.txt http://localhost:3005/api/admin/pending-mentors | jq

# E14: Approve mentor
curl -b cookies.txt -X PUT http://localhost:3005/api/admin/mentors/<id>/approve \
  -H "Content-Type: application/json" \
  -d '{"action":"APPROVE"}'

# E14b: Reject with reason
curl -b cookies.txt -X PUT http://localhost:3005/api/admin/mentors/<id>/approve \
  -H "Content-Type: application/json" \
  -d '{"action":"REJECT","reason":"Kualifikasi belum mencukupi"}'
```

---

## NOTIFICATION VERIFICATION

| Trigger | Recipient | Title | Contains |
|:---|:---|:---|:---|
| Tentor APPROVE | Learner | "Update Sesi Mentoring" | "disetujui" + meeting link |
| Tentor DECLINE | Learner | "Update Sesi Mentoring" | "ditolak" |
| Tentor COMPLETE | Learner | "Update Sesi Mentoring" | "selesai" |
| Tentor COMPLETE | Learner | "Beri Rating Sesi ⭐" | Rating reminder |
| Learner RATES | Learner | "Terima Kasih! 🙏" | Star count + session topic |
| Learner RATES | Tentor | "Rating Baru! ⭐" | Star count + session topic |
| Learner CANCELS | Tentor | "Sesi Dibatalkan" | Session topic |
| Learner CANCELS | Learner | "Refund Diproses" | 80% amount |
| Admin APPROVE | Mentor applicant | "Pengajuan Mentor Disetujui" | Dashboard link |
| Admin REJECT | Mentor applicant | "Pengajuan Mentor Ditolak" | Reason |
| APPROVE meeting | Tentor | "Meeting Link Dibuat" | Reminder to edit link |
| Auto-expire | (none) | SYSTEM cancelReason | Reason stored in DB |

---

## QUICK SMOKE TEST (3 minutes)

```
1. curl localhost:3005/api/mentors → returns JSON array
2. curl localhost:3000 → returns HTML (Vite dev server)
3. Login as learner → navigate to /learner → Mentoring visible in sidebar
4. Login as tentor (mentor.andi) → navigate to /tentor → Consultation Schedule loads
5. Quick booking: learner books → tentor approves → verify status changes
```

---

## POST-TEST CLEANUP

```sql
-- Delete test consultations
DELETE FROM consultations WHERE id > <highest_real_id>;

-- Reset test notifications
DELETE FROM notifications WHERE userId IN (SELECT id FROM users WHERE email LIKE '%test%');

-- Reset test transactions
DELETE FROM transactions WHERE description LIKE '%test%' OR description LIKE '%Refund%pembatalan%';
```
