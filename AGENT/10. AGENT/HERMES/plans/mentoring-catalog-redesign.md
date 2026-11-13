# Mentoring Tab → Tentor Catalog Redesign

> **For Hermes:** Execute one phase at a time. No commits without explicit user permission.

**Goal:** Replace the service-card consultation flow with a direct tentor-catalog approach: Mentoring tab shows tentor cards → click → full tentor catalog page with calendar, CV, experience, expertise, and booking form. Tentor can block days they're unavailable.

**Architecture:** Backend-first: add `experience` column + `mentor_blocked_days` table, build calendar endpoint, then restructure frontend to wire `Mentoring.tsx` / `MentorDetail.tsx` as the primary flow. Remove the old `Consultation.tsx` service-card view.

**Key discovery:** The `Mentoring.tsx` and `MentorDetail.tsx` files already exist and are mostly built, but were NEVER wired into `LearnerApp.tsx`. The Tab type includes `Mentoring` and `MentorDetail` but no JSX renders them. The old flow currently uses `Consultation.tsx` (`Consultation Service` tab) with its "main" → "book-session" view pattern. This plan rewires to the Mentoring pages and cleans up the old flow.

---

## Phase 0 — Verification (read-only)

### Task 0.1: Confirm DB state
- Verify `experience` column does NOT exist on `users`
- Verify `mentor_blocked_days` table does NOT exist
- Verify `consultation_slots` has 0 rows (need seed or tentor to create)
- Verify which tentors exist and their `cvurl`/`expertise` values

### Task 0.2: Confirm frontend wiring
- Read `LearnerApp.tsx` — confirm `Mentoring` and `MentorDetail` tabs have NO rendering JSX
- Read `Consultation.tsx` — confirm the "main" view with service-type cards
- Confirm which sidebar items point to `Consultation Service` vs `Mentoring`

### Task 0.3: Verify dev server
- Kill any running processes, start fresh: `npm run dev`
- `tsc --noEmit` → expect ~27 pre-existing errors (same as before)
- `curl http://localhost:3005/api/mentors` → verify endpoint works

---

## Phase 1 — Backend: Database + Calendar Endpoint

### Task 1.1: Add `experience` column to users
**Files:** `server/db/init.ts`
- Add `ALTER TABLE users ADD COLUMN IF NOT EXISTS experience TEXT` in the migration block
- Bump `SCHEMA_VERSION` by 1

### Task 1.2: Create `mentor_blocked_days` table
**Files:** `server/db/init.ts`
- Add `CREATE TABLE IF NOT EXISTS mentor_blocked_days (...)` inside a `runOnce` block
- Columns: `id VARCHAR(255) PRIMARY KEY`, `mentorId VARCHAR(255) NOT NULL`, `mentorName VARCHAR(255)`, `blockDate DATE NOT NULL`, `reason TEXT`, `createdAt TIMESTAMPTZ DEFAULT CURRENT_TIMESTAMP`
- Add index on `(mentorId, blockDate)`

### Task 1.3: Update `GET /api/mentors` to return cvurl + experience
**Files:** `server/routes/learner.routes.ts:16-97`
- Add `cvurl` and `experience` to the SELECT
- Map them into the returned mentor objects

### Task 1.4: Add tentor blocked-days CRUD endpoints
**Files:** `server/routes/mentoring.routes.ts`
- `GET /api/tentor/blocked-days` — returns blocked days for logged-in tentor
- `POST /api/tentor/blocked-days` — body: `{ blockDate, reason }`, insert into `mentor_blocked_days`
- `DELETE /api/tentor/blocked-days/:id` — delete by id (own rows only)

### Task 1.5: Add `GET /api/mentors/:id/calendar?month=YYYY-MM`
**Files:** `server/routes/mentoring.routes.ts`
- Query `consultation_slots` for this mentor's available slots
- Query `consultations` for booked sessions (SCHEDULED + APPROVED) in this month
- Query `mentor_blocked_days` for blocked dates in this month
- Merge into single response:
```json
{
  "slots": [{ "dayOfWeek": 1, "slotStart": "09:00", "slotEnd": "10:00", "sessionFee": 200000, "sessionDuration": 60 }],
  "bookedDates": [{ "date": "2026-08-12", "time": "09:00-10:00" }],
  "blockedDates": [{ "date": "2026-08-15", "reason": "Libur nasional" }]
}
```

### Task 1.6: Register routes + auth rules
**Files:** `server/index.ts`, `server/middleware/authorize.ts`
- The mentoring.routes.ts is already imported and wired — verify new endpoints are accessible
- Add auth rules for blocked-days endpoints (tentor-only)

### Task 1.7: Verify with curl
- Restart dev server
- `curl http://localhost:3005/api/mentors/:id/calendar?month=2026-08` → verify response shape
- `curl -X POST http://localhost:3005/api/tentor/blocked-days` (with cookie) → verify creates

---

## Phase 2 — Frontend: Wire Mentoring Tab in LearnerApp

### Task 2.1: Wire Mentoring tab in LearnerApp
**Files:** `src/learner/LearnerApp.tsx`
- Import `Mentoring` and `MentorDetail` (they're already imported? verify)
- Add `selectedMentor` state of type `Mentor | null`
- Add handler: `handleSelectMentor` → sets `selectedMentor`, switches to `MentorDetail` tab
- Add handler: `handleBackFromMentor` → clears `selectedMentor`, switches to `Mentoring` tab
- Add JSX:
  ```
  {activeTab === 'Mentoring' && <Mentoring language={language} onSelectMentor={...} />}
  {activeTab === 'MentorDetail' && selectedMentor && <MentorDetail mentor={...} ... />}
  ```
- Add to `TAB_SLUGS`: `Mentoring: 'mentoring'`

### Task 2.2: Wire sidebar
**Files:** `src/learner/components/layout/Sidebar.tsx`
- Confirm "Mentoring" sidebar item exists and points to `Mentoring` tab
- The sidebar already has "Consultation Service" → keep for now, will redirect in Phase 4

### Task 2.3: Verify tsc
- `npx tsc --noEmit` → same ~27 pre-existing errors, no new ones

---

## Phase 3 — Frontend: Tentor Catalog Page (MentorDetail.tsx rewrite)

### Task 3.1: Add calendar component to MentorDetail FORM step
**Files:** `src/learner/pages/mentoring/MentorDetail.tsx`
- Fetch calendar data: `useEffect` → `GET /api/mentors/:id/calendar?month=YYYY-MM`
- State: `calendarData`, `currentMonth` (YYYY-MM), etc.
- Build a visual month grid component below the booking form:
  - Header: month/year, prev/next arrows
  - 7-column grid: Sun-Sat headers
  - Each day cell colored:
    - **Default**: white background (no slot on this day of week)
    - **Green indicator**: tentor has a slot on this day → clickable
    - **Red strikethrough/disabled**: tentor blocked this day → not clickable
    - **Amber dot**: one or more bookings exist on this day
  - Clicking a green day auto-fills the booking form date and shows available time slots

### Task 3.2: Add CV section
**Files:** `src/learner/pages/mentoring/MentorDetail.tsx`
- Between the profile card and booking form, add a section:
  ```
  Tentor CV / Portofolio
  If mentor.cvurl → show link/embed (if PDF, show icon + download link)
  If no cvurl → "Belum ada CV" placeholder
  ```

### Task 3.3: Add Experience section
**Files:** `src/learner/pages/mentoring/MentorDetail.tsx`
- Between CV and expertise tags, add:
  ```
  Pengalaman
  mentor.experience → render as text (markdown-like paragraphs)
  If empty → "Belum ada data pengalaman"
  ```

### Task 3.4: Enhance booking form with blocked-day awareness
**Files:** `src/learner/pages/mentoring/MentorDetail.tsx`
- When user selects a date on the calendar or date input:
  - Check against `calendarData.blockedDates` — if blocked, show inline warning + disable "Proceed" button
  - Check against `calendarData.bookedDates` for the same time slot — if taken, show slot conflict UI (already implemented)
- The existing slot-conflict friendly decline screen (P2.3) stays

### Task 3.5: Verify tsc
- `npx tsc --noEmit` → same ~27 pre-existing errors

---

## Phase 4 — Cleanup: Redirect Old Consultation Flow

### Task 4.1: Redirect Consultation Service tab → Mentoring
**Files:** `src/learner/LearnerApp.tsx`
- Change: `{activeTab === 'Consultation Service' && <Consultation ... />}` 
- To: `{activeTab === 'Consultation Service' && <Mentoring language={language} onSelectMentor={handleSelectMentor} />}`
- This preserves backward compatibility — sidebar still says "Layanan Konsultasi" but renders the new Mentoring catalog

### Task 4.2: Update sidebar label
**Files:** `src/learner/components/layout/Sidebar.tsx`
- Optional: change "Consultation Service" label key to reflect it's now mentoring/catalog
- Or keep as-is — the URL slug remains `/learner/layanan-konsultasi`

### Task 4.3: Verify full flow
- Start dev server
- Navigate: Mentoring tab → see tentor cards → click tentor → see catalog with calendar, CV, experience → book → success
- Verify blocked days: as tentor, block a day → as learner, that day is disabled on calendar

---

## File Inventory

| File | Action | Phase |
|:---|:---|:--|
| `server/db/init.ts` | Add `experience` column + `mentor_blocked_days` table | P1 |
| `server/routes/learner.routes.ts` | Update `GET /api/mentors` to return cvurl + experience | P1 |
| `server/routes/mentoring.routes.ts` | Add blocked-days CRUD + calendar endpoint | P1 |
| `server/middleware/authorize.ts` | Auth rules for blocked-days endpoints | P1 |
| `src/learner/LearnerApp.tsx` | Wire Mentoring + MentorDetail tabs | P2 |
| `src/learner/components/layout/Sidebar.tsx` | Verify sidebar item | P2 |
| `src/learner/pages/mentoring/Mentoring.tsx` | Pass handleSelectMentor (no UI changes) | P2 |
| `src/learner/pages/mentoring/MentorDetail.tsx` | Calendar + CV + Experience + blocked-day awareness | P3 |
| `src/learner/pages/consultation/Consultation.tsx` | Not needed — kept for reference | P4 |

---

## Out of Scope (future phases)

- Tentor-side "Block Day" UI (tentor profile/schedule page) — planned as Phase 3 in original proposal, but needs tentor-side development
- Visual month calendar on mobile (grid is responsive but may need compact variant)
- CV upload by tentor (existing cvurl column, upload endpoint already exists in tentor profile edit)
- Experience editing by tentor (field exists after P1, editing is tentor profile scope)

---

## Notes

- **NO auto-commit.** Every commit requires explicit user permission.
- All changes go on branch `afdikk`.
- PostgreSQL Docker must be running (`docker compose up -d`).
- `tsc --noEmit` baseline: ~27 pre-existing errors — any INCREASE means a new bug.
- Design.md Section 7 rules apply: `rounded-lg` cards, `rounded-sm` badges, `rounded` inputs, `border` (not `border-2`).
