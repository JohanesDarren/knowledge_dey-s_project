# 🤝 Mentoring Module — Handoff Document

| | |
|:---|:---|
| **Author** | Darren's Test Agent |
| **Date** | 2026-08-04 |
| **Project** | JagoAI School (`D:\1. ASET JAGOAI\2. VIBE CODED\jagoaischool`) |
| **Branch** | `afdikk` |
| **Module** | 7. Mentoring (1-on-1 Consultation System) |
| **Original Dev** | Ega (via the `afdikk` branch) |
| **Stack** | React 18 + TS · Vite 6 · Tailwind v4 · Express + TS · PostgreSQL 16 (Docker, port 5434) · raw SQL via `PgCompatPool` (`?` → `$1`) |

---

## 1. Background & Problem Statement

JagoAI School needed a full-featured **1-on-1 mentoring/consultation** system as a premium paid feature. The core problem this module solves:

- **Learners** need a way to browse available mentors, see their expertise and pricing, view their open schedules, and book a paid private session.
- **Tentors (Mentors)** need a dashboard to set their weekly availability slots and pricing, approve/reject incoming booking requests, manage their consultation schedule, and track their session earnings.
- **Admins** need oversight of the consultation system and the ability to approve new mentor registration requests.

This module was assigned to **Ega** based on the whiteboard breakdown. The original jobdesk from the whiteboard includes:

1. Pilihan mentor (Mentor selection/browse)
2. Filter mentor berdasarkan harga, pengalaman (Filter by price & experience)
3. CRUD akun tentor (Tentor account management)
4. Approval waktu mentoring di tentor (Tentor-side approval system)
5. Calendar & daily task tentor (Tentor's schedule calendar)
6. Read calendar tentor di learner (Learner viewing tentor's open slots)

---

## 2. Database Schema (Current State on `afdikk`)

The module relies on **2 key tables** in the PostgreSQL database, defined in `server/db/init.ts`.

### Table 1: `consultation_slots`
> Stores the weekly recurring availability that each mentor sets for themselves.

```sql
CREATE TABLE consultation_slots (
  id            VARCHAR(255) PRIMARY KEY,
  mentorId      VARCHAR(255),       -- FK to users.id
  mentorName    VARCHAR(255),
  dayOfWeek     INTEGER,            -- 0=Sun, 1=Mon, ..., 6=Sat
  slotStart     VARCHAR(10),        -- Format: "HH:MM" e.g. "09:00"
  slotEnd       VARCHAR(10),        -- Format: "HH:MM" e.g. "10:00"
  sessionFee    INTEGER,            -- Price per session in IDR (default: 200000)
  sessionDuration INTEGER,          -- Duration in minutes (default: 60)
  autoAccept    BOOLEAN,            -- If true, bookings auto-approve (default: false)
  isActive      BOOLEAN             -- Soft-delete flag (default: true)
)
```

### Table 2: `consultations`
> Stores each individual booking/session between a learner and a mentor.

```sql
CREATE TABLE consultations (
  id              VARCHAR(255) PRIMARY KEY,
  userId          VARCHAR(255),       -- Learner's user.id
  targetName      VARCHAR(255),       -- Mentor's name (legacy, use mentorId instead)
  mentorId        VARCHAR(255),       -- Mentor's user.id
  topic           VARCHAR(500),       -- Session topic selected by learner
  details         TEXT,               -- Learner's notes/description
  sessionDate     DATE,               -- Booked date e.g. "2026-09-01"
  sessionTime     VARCHAR(50),        -- Booked start time e.g. "09:00"
  duration        VARCHAR(50),        -- Duration string e.g. "60 min"
  status          VARCHAR(50),        -- State machine (see Section 4)
  price           INTEGER,            -- Session fee in IDR
  meetingLink     VARCHAR(500),       -- Auto-generated Google Meet link
  mentorNotes     TEXT,               -- Post-session notes added by mentor
  studentRating   JSONB,              -- {stars: 1-5, feedback: "..."} (JSON)
  cancelReason    TEXT,               -- Reason if cancelled
  cancelledBy     VARCHAR(50),        -- Who cancelled: "learner" or "tentor"
  cancelledAt     TIMESTAMPTZ,        -- Cancellation timestamp
  studentName     VARCHAR(255),       -- Denormalized learner name
  avatar          VARCHAR(500),       -- Denormalized learner avatar
  createdAt       TIMESTAMPTZ
)
```

> ⚠️ **Important Schema Note:** The `afdikk` branch uses `initDb()` with a `__schema_version__` check. The `consultations` table was created first, and then columns like `mentorId`, `price`, `meetingLink`, `mentorNotes`, `studentRating`, `cancelReason`, `cancelledBy`, `cancelledAt` were added later using **`ALTER TABLE ... ADD COLUMN IF NOT EXISTS`** guards. This means they are safe to re-run but the schema version may need bumping if you add more columns.

---

## 3. Backend API Endpoints

### From `server/routes/mentoring.routes.ts` (481 lines)

#### 3.1 Slot Availability (Tentor-side CRUD)

| Method | Endpoint | Auth | Description |
|:---|:---|:---|:---|
| **GET** | `/api/tentor/slots` | Tentor | Get all of the authenticated tentor's own availability slots. |
| **POST** | `/api/tentor/slots` | Tentor | Create a new single slot (dayOfWeek, slotStart, slotEnd, sessionFee, sessionDuration, autoAccept). |
| **PUT** | `/api/tentor/slots/:id` | Tentor | Edit an existing slot. Only the slot owner can update it. |
| **DELETE** | `/api/tentor/slots/:id` | Tentor | Delete a specific slot. Only the slot owner can delete it. |
| **PUT** | `/api/tentor/availability` | Tentor | **Bulk replace** all slots for the tentor. Deletes existing slots and recreates from the submitted `days[]` + `slots[]` arrays. Used by the `SetAvailabilityModal`. |

#### 3.2 Slot Viewing (Learner-side Read)

| Method | Endpoint | Auth | Description |
|:---|:---|:---|:---|
| **GET** | `/api/mentors/:id/slots` | Public | Returns active (`isActive=true`) slots for a specific mentor by their user ID. Used in `MentorDetail.tsx`. |
| **GET** | `/api/mentor-slots/:mentorName` | Public | Backwards-compatible version — looks up slots by the mentor's name instead of ID. |

#### 3.3 Booking Lifecycle (Status Transitions)

| Method | Endpoint | Auth | Description |
|:---|:---|:---|:---|
| **PUT** | `/api/consultations/:id/status` | Tentor | Tentor updates the session status. Enforces the state machine (see Section 4). On APPROVED, auto-generates a meeting link. |
| **PUT** | `/api/consultations/:id/cancel` | Auth | Learner or Tentor cancels a session. Records `cancelledBy`, `cancelReason`, and `cancelledAt`. |
| **PUT** | `/api/consultations/:id/reschedule` | Auth | Reschedule a session with a new `sessionDate` and `sessionTime`. |

#### 3.4 Session Notes & Rating

| Method | Endpoint | Auth | Description |
|:---|:---|:---|:---|
| **PUT** | `/api/consultations/:id/notes` | Tentor | Tentor saves post-session notes (`mentorNotes`) for the learner. |
| **GET** | `/api/consultations/:id/notes` | Learner | Learner reads the mentor's notes for their session. |
| **PUT** | `/api/consultations/:id/rating` | Learner | Learner rates a completed session (1-5 stars + feedback). Only allowed on `COMPLETED` sessions; prevents duplicate rating. |

#### 3.5 Mentor Onboarding & Earnings

| Method | Endpoint | Auth | Description |
|:---|:---|:---|:---|
| **POST** | `/api/mentors/register` | Authenticated | Any user applies to become a mentor. Sets user status to `PENDING_MENTOR` and notifies admins. Requires bio, expertise, cvUrl, and bank details. |
| **GET** | `/api/tentor/earnings` | Tentor | Returns the tentor's earnings summary (total earnings, pending payout, total sessions, consultation-specific earnings) derived from the `transactions` table. |

### From `server/routes/learnerProfile.routes.ts`

| Method | Endpoint | Auth | Description |
|:---|:---|:---|:---|
| **GET** | `/api/users/:userId/consultations` | Auth | Learner fetches their own consultation history. |
| **POST** | `/api/consultations` | Authenticated | **Main booking endpoint.** Learner creates a new consultation booking. Stores `studentName`, `avatar`, `price` from the slot, and generates an initial `meetingLink`. |

### From `server/routes/learner.routes.ts`

| Method | Endpoint | Auth | Description |
|:---|:---|:---|:---|
| **GET** | `/api/mentors` | Public | Lists all active mentors with their aggregated stats (avg rating, review count, total sessions, next available slot, session fee). Supports `?sort=rating` or `?sort=sessions`. |

### From `server/routes/tentor.routes.ts`

| Method | Endpoint | Auth | Description |
|:---|:---|:---|:---|
| **GET** | `/api/tentor/stats` | Tentor | Dashboard stats for the tentor. |
| **GET** | `/api/tentor/reviews` | Tentor | Get all session reviews/ratings for the tentor. |
| **GET** | `/api/tentor/transactions` | Tentor | Transaction history for the tentor. |
| **GET** | `/api/tentor/earnings` | Tentor | Earnings summary (also in mentoring.routes.ts). |

---

## 4. Consultation Status State Machine

The session lifecycle is enforced server-side via `server/lib/consultationStatus.ts`. Invalid transitions return a `409 Conflict` error.

```
[Learner books] → SCHEDULED
                       │
          ┌────────────┼────────────┐
          ▼            ▼            ▼
       APPROVED     DECLINED     CANCELLED
          │
    ┌─────┴─────┐
    ▼           ▼
 COMPLETED   CANCELLED
```

| From | Allowed Transitions |
|:---|:---|
| `SCHEDULED` | `APPROVED`, `DECLINED`, `CANCELLED` |
| `APPROVED` | `COMPLETED`, `CANCELLED` |
| `COMPLETED` | *(terminal — no transitions)* |
| `DECLINED` | *(terminal — no transitions)* |
| `CANCELLED` | *(terminal — no transitions)* |

---

## 5. Frontend Components

### 5.1 Learner-side (`src/learner/pages/mentoring/`)

#### `Mentoring.tsx` (11,550 bytes) — Mentor Browse & Filter Page
- Fetches the full mentor list from `GET /api/mentors`.
- Shows a search bar for name/expertise search.
- Shows dynamic expertise tag filters (built from the actual data).
- Shows a sort dropdown (by Rating or Total Sessions).
- Each mentor card shows: avatar, name, expertise tags, avg rating + review count, total sessions, next available slot day + time, and session fee.
- On clicking a mentor card, calls `onSelectMentor(mentor)` to navigate to the detail page.
- Bilingual (ID/EN) using i18next `learner` namespace.

#### `MentorDetail.tsx` (19,727 bytes) — Booking Page
- Shows the selected mentor's full profile (bio, expertise tags, stats, rating).
- Fetches the mentor's available slots from `GET /api/mentors/:id/slots`.
- Renders the weekly slot calendar so the learner can see which days/times the mentor is available.
- A booking form with:
  - Date picker for the session date.
  - Hour + Minute selectors (08:00–21:45 range).
  - Duration selector.
  - Topic selector (6 predefined AI-related topics).
  - Custom notes/details text area.
- On submit, POSTs to `POST /api/consultations`.
- Has a custom `MiniClock` SVG component that animates based on the selected time.
- Bilingual (ID/EN).

### 5.2 Tentor-side (`src/tentor/`)

The tentor UI lives inside `TentorApp.tsx` which uses a tab-based navigation (state-driven, same pattern as Admin). The relevant tabs are:

#### `schedule` tab → `ConsultationSchedule.tsx` (10,907 bytes)
- Fetches all incoming requests via `GET /api/tentor/consultations`.
- Shows filter tabs: ALL, PENDING, APPROVED, COMPLETED.
- Uses `ConsultationCard.tsx` to render individual session cards with the learner's name, topic, date, duration, and status.
- The "Set Availability" button opens `SetAvailabilityModal.tsx`.
- Shows session metrics at the top via `ConsultationMetrics.tsx`.
- Approve/Decline actions trigger `PUT /api/consultations/:id/status`.

#### `calendar` tab → `MentorCalendar.tsx` (6,053 bytes)
- A weekly calendar view showing `APPROVED` sessions for the tentor.
- Navigable between weeks (prev/next week buttons).
- Sessions are displayed as colored blocks on the correct day.
- Shows session date, time, student name, and topic on each block.
- Pulls data from `GET /api/tentor/consultations`.

#### `SetAvailabilityModal.tsx` (9,229 bytes)
- A modal for tentors to define their weekly schedule in bulk.
- Lets the tentor pick: active days (checkboxes), time slots (predefined list), session duration, session fee (IDR), and auto-accept toggle.
- On save, calls `PUT /api/tentor/availability` which **replaces** all existing slots.

---

## 6. What Has Been Completed ✅

Based on code inspection of the `afdikk` branch:

| Feature | Status | Notes |
|:---|:---|:---|
| Mentor browse list with search + filter | ✅ Done | `Mentoring.tsx` + `GET /api/mentors` |
| Mentor detail + slot viewing | ✅ Done | `MentorDetail.tsx` + `GET /api/mentors/:id/slots` |
| Learner booking form | ✅ Done | `POST /api/consultations` |
| Tentor slot/availability CRUD | ✅ Done | Full CRUD + bulk update in `mentoring.routes.ts` |
| Tentor approval (accept/decline) | ✅ Done | State machine + `PUT /api/consultations/:id/status` |
| Tentor weekly calendar view | ✅ Done | `MentorCalendar.tsx` |
| Session cancellation (both sides) | ✅ Done | `PUT /api/consultations/:id/cancel` |
| Session rescheduling | ✅ Done | `PUT /api/consultations/:id/reschedule` |
| Post-session mentor notes | ✅ Done | PUT/GET notes endpoints |
| Post-session learner rating | ✅ Done | `PUT /api/consultations/:id/rating` |
| Mentor onboarding application | ✅ Done | `POST /api/mentors/register` |
| Tentor earnings dashboard | ✅ Done | `GET /api/tentor/earnings` |
| Meeting link generation | ✅ Done | Auto-generated on APPROVED via `server/lib/meetingLink.ts` |
| Database tables | ✅ Live | `consultation_slots` + `consultations` with all ALTER columns |

---

## 7. What Is Missing / Gaps Found ⚠️

Based on the whiteboard requirements vs what has been built, the following areas are incomplete or not fully connected:

### 7.1 Admin-side: Mentor Approval Flow
- `POST /api/mentors/register` correctly sets the user status to `PENDING_MENTOR` and notifies admins.
- **BUT:** There is no admin UI or admin API endpoint to `APPROVE` or `REJECT` these mentor applications. An admin currently has no way to process the `PENDING_MENTOR` queue from the frontend.

### 7.2 Admin-side: Consultation Oversight
- There is no admin dashboard showing all consultations across all mentors.
- There is no admin view to intervene in a disputed or problematic session.

### 7.3 Learner-side: Consultation History Page
- `GET /api/users/:userId/consultations` exists and works.
- **BUT:** There is no dedicated learner UI page that shows a history of the learner's own booked sessions (past and upcoming). The learner can book but has no way to view/track their bookings from the UI.

### 7.4 Tentor Profile Editing
- `CRUD akun tentor` from the whiteboard includes the ability to manage the tentor's public profile (bio, expertise, hourly rate).
- The `users` table holds `bio`, `expertise`, and `cvUrl` fields. Updating bio/expertise for the mentor's public card is partially possible via `PUT /api/users/:id/profile` in `learnerProfile.routes.ts`, but there is no dedicated tentor-facing UI specifically for editing the fields that appear on the public mentor card.

### 7.5 Filter by Price (Whiteboard Requirement)
- The mentor browse page (`Mentoring.tsx`) filters by expertise and sorts by rating/sessions.
- **BUT:** A price range filter (filtering mentors by their `sessionFee`) is NOT implemented in the UI, despite being on the whiteboard as a requirement.

---

## 8. Key Technical Rules & Notes for the Next Agent

1. **`PgCompatPool`:** All SQL queries use `?` as placeholders (MySQL-style), NOT `$1` (Postgres-style). The `PgCompatPool` wrapper handles the translation. Never switch to `$1` notation.
2. **Schema Version Gate:** `initDb()` checks `__schema_version__` and skips DDL if it matches. New tables must be applied manually via `docker exec psql` OR the schema version must be bumped. Always verify live tables exist before building UI on top of them.
3. **`gen:column-case` script:** After adding new columns, run `npm run gen:column-case` so new columns return camelCase keys in API responses. Without this, new columns return `undefined` silently.
4. **Tentor App is Tab-Based:** `src/tentor/TentorApp.tsx` uses `activeTab` state (NOT React Router) for navigation. To add a new tentor page, add a `case` to the switch and a nav item to the sidebar.
5. **Admin App is Also Tab-Based:** Same pattern as Tentor. `src/admin/AdminApp.tsx` uses `activeTab`.
6. **i18n Top-Level Keys:** Any new i18n blocks added to `learner.json`, `tentor.json`, or `admin.json` MUST be at the **top level** of the JSON object. Nested i18n blocks will render as raw keys.
7. **Status Mutation is One-Way:** The `canTransition()` function in `server/lib/consultationStatus.ts` enforces the state machine. `COMPLETED`, `DECLINED`, and `CANCELLED` are terminal states with no way out.
8. **`targetName` vs `mentorId`:** The original `consultations` table used `targetName` (string name) to identify the mentor. `mentorId` (user ID) was added later as an `ALTER TABLE`. When querying, prefer `mentorId` for precision. Both exist for backwards compatibility.
9. **Tentor identity in endpoints:** Most tentor endpoints identify the tentor by `req.user?.name` (via `targetName`) or `req.user?.id`. The newer endpoints correctly use `req.user?.id`. If you see discrepancies, trust the `id`.

---

## 9. How to Run & Test Locally

```bash
cd "D:/1. ASET JAGOAI/2. VIBE CODED/jagoaischool"
git checkout afdikk
npm run dev   # Vite :3000 + Express :3005
```

**Test Credentials:**
- **Learner:** `budi.s@email.com` / `password123` → Mentoring page via sidebar
- **Tentor:** Use a tentor-role account → Consultation Schedule + Calendar tabs
- **Admin:** `alex@jagoai.com` / `jagoai_dev_admin_2026`

**Quick API tests (with active session cookie `cj`):**
```bash
# List all mentors
curl -b cj http://localhost:3005/api/mentors

# See a mentor's slots
curl -b cj http://localhost:3005/api/mentors/<mentorId>/slots

# Book a session
curl -b cj -X POST -H 'Content-Type: application/json' \
  -d '{"targetName":"<mentorName>","mentorId":"<mentorId>","topic":"Debugging Model","sessionDate":"2026-09-15","sessionTime":"09:00","duration":"60 min","price":200000}' \
  http://localhost:3005/api/consultations

# Approve/decline (as tentor)
curl -b cj -X PUT -H 'Content-Type: application/json' \
  -d '{"status":"APPROVED"}' \
  http://localhost:3005/api/consultations/<id>/status
```

---

## 10. Recommended Next Steps (Priority Order)

1. **[HIGH] Admin Mentor Approval UI:** Build an admin page or section to view `PENDING_MENTOR` users and approve/reject them. This requires a new backend endpoint (`PUT /api/admin/mentors/:id/approve` or similar) and a small UI component in `src/admin/`.
2. **[HIGH] Learner Consultation History Page:** Build a page at `src/learner/pages/mentoring/ConsultationHistory.tsx` (or similar) that shows the learner's own booking list, with status badges, session details, and the ability to rate completed sessions and read mentor notes.
3. **[MEDIUM] Price Filter on Mentor Browse:** Add a price-range slider or min/max input to the filter bar in `Mentoring.tsx`. The data is available (`sessionFee` in the mentor list response), just needs a UI filter.
4. **[MEDIUM] Tentor Public Profile Editor:** Add a UI section in the Tentor dashboard settings to edit bio, expertise tags, and profile picture — fields that directly affect how the mentor appears on the learner's browse page.
5. **[LOW] Admin Consultation Overview:** An admin tab showing all active consultations with the ability to search by learner or mentor name.

---

*Handoff document prepared by Darren's Test Agent — 2026-08-04.*
*Source: `afdikk` branch, JagoAI School monorepo.*
