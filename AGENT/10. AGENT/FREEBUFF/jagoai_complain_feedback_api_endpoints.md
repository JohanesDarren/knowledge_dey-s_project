# 📡 JagoAI School — Complain & Feedback Module: Complete Endpoint Reference

**Module Owner:** Darren (Feedback, Complain & Rating)
**Project:** JagoAI School (`D:\1. ASET JAGOAI\2. VIBE CODED\jagoaischool`)
**Last updated:** 2026-08-03 · **Status:** 🟢 All endpoints live & validated (33/33 E2E PASS)

---

## 0. How to read this document

- **Auth** column: `public` = no login needed · `AUTH` = any logged-in user · `admin` = role `admin` / `superadmin`
- **Frontend** column:
  - ✅ **Has UI** = a screen/component already calls this endpoint
  - 🟦 **Endpoint-first** = endpoint is built & tested but **no frontend/placeholder exists yet** (build the UI later)
- **Ticket number:** every ticket gets a human-readable `ticketNo` in the format **`JGS-<id>`** (e.g. `JGS-1785764732300116`), derived from the collision-free unique DB id. It is returned by `POST /api/support`, `GET /api/support`, `GET /api/support/all`, `GET /api/support/:id`, and appears in all ticket notifications.
- **Error shape:** every failure returns `{ "error": "<pesan Bahasa Indonesia>" }` with an appropriate HTTP status (400 validation / 401 unauthenticated / 403 forbidden / 404 not found / 409 duplicate / 500 server).
- **DB:** PostgreSQL via the `PgCompatPool` facade (mysql2-style `?` placeholders, camelCase row keys). Files: `server/routes/support.routes.ts`, `server/routes/feedback.routes.ts`, `server/routes/authReset.routes.ts` (support form), RBAC in `server/middleware/authorize.ts`.

---

## PART A — 💬 Complain / Support System (Tickets)

| # | Method & Path | Auth | Frontend | Description |
|---|---|:---:|:---:|---|
| A1 | `GET /api/support/config` | public | ✅ Learner Support Hub | Public contact config: WhatsApp number, support email, ticket categories. No secrets. |
| A2 | `POST /api/auth/support` | public | ✅ Landing FAQ form | Anonymous "contact support" form (email + message). Rate-limited (5/15 min/IP). Emails support inbox via SMTP + notifies admin id `6`. |
| A3 | `POST /api/support` | AUTH | ✅ Learner Support Hub | Create a support ticket. Notifies **all admins** (in-app) + emails support inbox when SMTP is configured. |
| A4 | `GET /api/support` | AUTH | ✅ Learner "Tiket Saya" | List the **logged-in user's own** tickets, newest first. Rows include `ticketNo`. |
| A5 | `GET /api/support/:id` | AUTH (owner or admin) | 🟦 **Endpoint-first** | Single-ticket detail incl. admin `reply`. Owner sees own; admin/superadmin sees any; anyone else → `403`. |
| A6 | `GET /api/support/all` | admin | ✅ Admin Support Desk | List **all** tickets. Now supports server-side filters: `?status=` `?priority=` `?category=` (additive `AND`). |
| A7 | `PUT /api/support/:id` | admin | ✅ Admin Support Desk | Update ticket: `status` (OPEN/IN_PROGRESS/RESOLVED), `reply`, `assignedTo`. **Seeds a notification to the owner on every action** (see §C). |
| A8 | `DELETE /api/support/:id` | admin | ✅ Admin Support Desk (button) | Delete a ticket — **only when `status = RESOLVED`** (else `400`). Notifies the owner ("Tiket Anda telah dihapus"). |
| A9 | `GET /api/audit-logs` | admin | ✅ Admin Audit Log page | Recent 500 audit log entries (related observability endpoint). |

### A3 — POST /api/support (create ticket)
```jsonc
// Request
{ "subject": "Video buram di modul 2", "message": "Detail keluhan...",
  "priority": "URGENT",            // NORMAL | URGENT  (default NORMAL)
  "category": "TECHNICAL",         // GENERAL | TECHNICAL | PAYMENT | COURSE | ACCOUNT (invalid → GENERAL)
  "channel": "TICKET" }            // TICKET | WHATSAPP | EMAIL | ARTICLE (invalid → TICKET)
// Response 201
{ "success": true, "id": "1785764732300116", "ticketNo": "JGS-1785764732300116" }
```
Side effects: in-app notification to **every** admin (`Tiket Dukungan Baru` → `"<name>: <subject>"`), SMTP email to `app_settings.supportEmail` (graceful no-op if SMTP unset). Duplicates are **allowed** (only feedback has 409 guards).

### A7 — PUT /api/support/:id (admin update — notification matrix)
```jsonc
// Any combination of:
{ "status": "IN_PROGRESS" | "OPEN" | "RESOLVED",
  "reply": "Kami sudah perbaiki...",
  "assignedTo": "6" }
```
| Action | Owner notification |
|---|---|
| `status: IN_PROGRESS` | `Tiket Anda sedang diproses` (skipped if a `reply` is sent in the same call — one clear notification instead of two) |
| `status: RESOLVED` | `Tiket Anda telah selesai` + sets `closedAt` |
| `status: OPEN` (reopen) | `Tiket Anda dibuka kembali` + clears `closedAt` |
| `reply` | `Balasan untuk tiket Anda` |
| ticket not found | `404` (before any writes) |

### A8 — DELETE /api/support/:id (guards)
- `404` if ticket doesn't exist · `400` if not `RESOLVED` (defense-in-depth; UI also hides the button) · `200 { success: true }` + owner deletion notification.

### A6 — GET /api/support/all (server-side filters — new)
```
GET /api/support/all?status=OPEN&priority=URGENT&category=TECHNICAL
```
All params optional, combined with `AND`. Invalid values simply return empty results (no enum validation — consistent with handler style). The admin UI still filters client-side; these params exist for API clients.

---

## PART B — ⭐ Feedback & Rating System

### B1. ECOL — Evaluasi Akhir Kursus (End-of-Course/Learning feedback)

*Gate: a learner must submit ECOL before downloading a certificate — enforced server-side in `certificates.routes.ts` with `403 ECOL_REQUIRED`.*

| # | Method & Path | Auth | Frontend | Description |
|---|---|:---:|:---:|---|
| B1a | `POST /api/ecol` | AUTH | ✅ EcolModal (course detail/player) | Submit ECOL for a course **or** learning path. `409` if already submitted for that course/learning path. |
| B1b | `GET /api/ecol/check/:courseId` | AUTH | 🟦 **Endpoint-first** | `{ submitted: boolean }` — convenient pre-check before showing the form (cert gate itself is server-side; no learner UI calls this yet). |
| B1c | `GET /api/ecol/mine` | AUTH | 🟦 **Endpoint-first** | Learner's **own** ECOL history, joined with `courseTitle` / `learningPathTitle`. |
| B1d | `GET /api/ecol` | admin | ✅ Admin Analytics (ECOL tab) | All submissions with learner + course + learning-path info, newest first. |
| B1e | `DELETE /api/ecol/:id` | admin | 🟦 **Endpoint-first** | Hard-delete an ECOL submission. `404` if missing. |

```jsonc
// POST /api/ecol — Request (courseId OR learningPathId required)
{ "courseId": "c_123", "learningPathId": null, "overallRating": 5,
  "feedbackText": "...", "contentQuality": 4, "instructorRating": 5,
  "platformExperience": 4, "suggestions": "...", "surveyData": { "q1": "a" } }
// Response 201: { "success": true, "id": "..." }
```
All `*Rating` fields must be 1–5 (DB CHECK constraints enforce it).

### B2. Tentor Ratings

| # | Method & Path | Auth | Frontend | Description |
|---|---|:---:|:---:|---|
| B2a | `POST /api/tentor-ratings` | AUTH | ✅ TentorRatingForm (course player/detail) | Rate a tentor for a course (1–5 + sub-scores). `409` on duplicate (learner+tentor+course). |
| B2b | `GET /api/tentor-ratings/:tentorId` | public (PUBLISHED only) | 🟦 **Endpoint-first** | Ratings for one tentor. Admin may pass `?includeHidden=1` to also see HIDDEN (moderated) rows. Only admin Analytics uses it today. |
| B2c | `GET /api/tentor-ratings/mine` | AUTH | 🟦 **Endpoint-first** | Learner's **own** ratings, joined with `tentorName` + `courseTitle`. ⚠️ Registered **before** `/:tentorId` so `mine` is never treated as an id. |
| B2d | `GET /api/tentor-ratings` | admin | ✅ Admin Analytics (Tentor tab) | Per-tentor aggregates: count, `avgRating`, `avgTeachingSkill`, `avgCommunication`, `avgHelpfulness` — **PUBLISHED only**. |
| B2e | `PUT /api/tentor-ratings/:id` | admin | ✅ Admin Analytics (moderate) | Change moderation `status` (e.g. PUBLISHED ↔ HIDDEN). |
| B2f | `DELETE /api/tentor-ratings/:id` | admin | 🟦 **Endpoint-first** | Hard-delete a rating (beyond hide/flag). `404` if missing. |

```jsonc
// POST /api/tentor-ratings — Request
{ "tentorId": "5", "courseId": "c_123", "rating": 5,
  "reviewText": "Mantap!", "teachingSkill": 5, "communication": 4, "helpfulness": 5 }
// Response 201: { "success": true, "id": "..." }
```

### B3. Learning Path Feedback

| # | Method & Path | Auth | Frontend | Description |
|---|---|:---:|:---:|---|
| B3a | `POST /api/learning-path-feedback` | AUTH | ✅ LearningPathFeedbackModal | Feedback for a learning path (rating 1–5, `difficulty`, `wouldRecommend`). `409` on duplicate (learner+path). |
| B3b | `GET /api/learning-path-feedback/mine` | AUTH | 🟦 **Endpoint-first** | Learner's **own** LP feedback, joined with `learningPathTitle`. |
| B3c | `GET /api/learning-path-feedback` | admin | ✅ Admin Analytics (LP tab) | All LP feedback with learner + path info, newest first. |
| B3d | `DELETE /api/learning-path-feedback/:id` | admin | 🟦 **Endpoint-first** | Hard-delete. `404` if missing. |

```jsonc
// POST — Request
{ "learningPathId": "lp_1", "rating": 4, "feedbackText": "...",
  "difficulty": "MEDIUM", "wouldRecommend": true }
// Response 201: { "success": true, "id": "..." }
```

### B4. Platform Feedback (general)

| # | Method & Path | Auth | Frontend | Description |
|---|---|:---:|:---:|---|
| B4a | `POST /api/feedback` | AUTH | ✅ PlatformFeedbackModal (learner Settings) | General platform feedback (`category` + optional `rating`). **No** duplicate guard (intentional — repeated feedback is allowed). |
| B4b | `GET /api/feedback/mine` | AUTH | 🟦 **Endpoint-first** | Learner's **own** feedback **including the admin's `adminReply`/`adminReplyAt`** — the future "my feedback" page can render reply status. |
| B4c | `GET /api/feedback` | admin | ✅ Admin Analytics (Platform tab) | All feedback with user info, newest first. |
| B4d | `PUT /api/feedback/:id` | admin | ✅ Admin Analytics (reply modal) | Set `status` and/or `adminReply` (+`adminReplyAt`). |
| B4e | `DELETE /api/feedback/:id` | admin | 🟦 **Endpoint-first** | Hard-delete. `404` if missing. |

```jsonc
// POST — Request
{ "category": "GENERAL", "rating": 4, "feedbackText": "Aplikasinya keren!" }
// Response 201: { "success": true, "id": "..." }

// PUT /api/feedback/:id — Request (either/both)
{ "status": "RESOLVED", "adminReply": "Terima kasih atas masukannya 🙏" }
```

---

## PART C — 🔔 Notification Loop (related endpoints the complain flow uses)

Every admin action on a ticket (create→admins; in-progress / resolve / reopen / reply / delete → owner) writes a row into `notifications`. Learners & admins read them through the shared user-notification endpoints:

| # | Method & Path | Auth | Frontend | Description |
|---|---|:---:|:---:|---|
| C1 | `GET /api/users/:id/notifications` | AUTH (own id) | ✅ Learner bell + Notifications page | List the user's in-app notifications. |
| C2 | `PUT /api/notifications/read-all` | AUTH | ✅ Notifications pages | Mark all as read. |
| C3 | `PUT /api/notifications/:id` | AUTH | ✅ Notifications pages | Mark one as read. |

---

## PART D — 🗺️ Frontend coverage matrix (what has UI vs endpoint-first)

| Endpoint | UI placeholder | Where |
|---|:---:|---|
| `GET /api/support/config` | ✅ | `src/learner/pages/support/Support.tsx` |
| `POST /api/auth/support` | ✅ | Landing FAQ (`Landing.tsx` / `LearnerLandingContent.tsx`) |
| `POST /api/support` | ✅ | Learner Support Hub |
| `GET /api/support` | ✅ | Learner "Tiket Saya" |
| **`GET /api/support/:id`** | 🟦 **none yet** | *future ticket-detail/thread page* |
| `GET /api/support/all` (+ filters) | ✅ | Admin Support Desk |
| `PUT /api/support/:id` | ✅ | Admin Support Desk (reply/status) |
| `DELETE /api/support/:id` | ✅ | Admin Support Desk (RESOLVED-only) |
| `GET /api/audit-logs` | ✅ | Admin Audit Log |
| `POST /api/ecol` | ✅ | `EcolModal` (course detail/player) |
| **`GET /api/ecol/check/:courseId`** | 🟦 **none yet** | *cert-gate is server-side; a UI pre-check can use this* |
| **`GET /api/ecol/mine`** | 🟦 **none yet** | *future "My Feedback" page* |
| `GET /api/ecol` | ✅ | Admin Analytics — ECOL tab |
| **`DELETE /api/ecol/:id`** | 🟦 **none yet** | *future admin moderation* |
| `POST /api/tentor-ratings` | ✅ | `TentorRatingForm` (course player/detail)* |
| **`GET /api/tentor-ratings/:tentorId`** | 🟦 **none (learner side)** | admin Analytics only (`?includeHidden=1`) |
| **`GET /api/tentor-ratings/mine`** | 🟦 **none yet** | *future "My Feedback" page* |
| `GET /api/tentor-ratings` | ✅ | Admin Analytics — Tentor tab |
| `PUT /api/tentor-ratings/:id` | ✅ | Admin Analytics (hide/flag) |
| **`DELETE /api/tentor-ratings/:id`** | 🟦 **none yet** | *future admin moderation* |
| `POST /api/learning-path-feedback` | ✅ | `LearningPathFeedbackModal` |
| **`GET /api/learning-path-feedback/mine`** | 🟦 **none yet** | *future "My Feedback" page* |
| `GET /api/learning-path-feedback` | ✅ | Admin Analytics — LP tab |
| **`DELETE /api/learning-path-feedback/:id`** | 🟦 **none yet** | *future admin moderation* |
| `POST /api/feedback` | ✅ | `PlatformFeedbackModal` (learner Settings) |
| **`GET /api/feedback/mine`** | 🟦 **none yet** | *future "My Feedback" page (shows admin reply)* |
| `GET /api/feedback` | ✅ | Admin Analytics — Platform tab |
| `PUT /api/feedback/:id` | ✅ | Admin Analytics (reply modal) |
| **`DELETE /api/feedback/:id`** | 🟦 **none yet** | *future admin moderation* |

\* Known gap: no seeded course has a `mentorId`, so the "Nilai Tentor" button is currently unreachable in the UI — the API + form are fully verified (201/409). Assign a mentor to a course to surface it.

---

## PART E — 🆕 Endpoint-first additions (built & validated, awaiting UI)

Built in this session so every feature has a complete API before any frontend work:

1. `GET /api/support/:id` — owner-or-admin ticket detail (IDOR-guarded).
2. `GET /api/support/all` — now accepts `?status=&priority=&category=` server-side filters.
3. `GET /api/ecol/mine` — learner's own ECOL history.
4. `DELETE /api/ecol/:id` — admin hard-delete.
5. `GET /api/tentor-ratings/mine` — learner's own ratings (registered **before** `/:tentorId`).
6. `DELETE /api/tentor-ratings/:id` — admin hard-delete (complements PUT moderate).
7. `GET /api/learning-path-feedback/mine` — learner's own LP feedback.
8. `DELETE /api/learning-path-feedback/:id` — admin hard-delete.
9. `GET /api/feedback/mine` — learner's own platform feedback **incl. admin reply**.
10. `DELETE /api/feedback/:id` — admin hard-delete.

### Quick curl examples (new endpoints)
```bash
# Learner — my feedback across all four types
curl -b cookies.txt http://localhost:3005/api/ecol/mine
curl -b cookies.txt http://localhost:3005/api/tentor-ratings/mine
curl -b cookies.txt http://localhost:3005/api/learning-path-feedback/mine
curl -b cookies.txt http://localhost:3005/api/feedback/mine

# Learner — own ticket detail (403 for someone else's id)
curl -b cookies.txt http://localhost:3005/api/support/1785764732300116

# Admin — filtered ticket list
curl -b admin.txt "http://localhost:3005/api/support/all?status=OPEN&priority=URGENT&category=TECHNICAL"

# Admin — delete feedback records (403 for learners)
curl -b admin.txt -X DELETE http://localhost:3005/api/tentor-ratings/<id>
curl -b admin.txt -X DELETE http://localhost:3005/api/ecol/<id>
curl -b admin.txt -X DELETE http://localhost:3005/api/learning-path-feedback/<id>
curl -b admin.txt -X DELETE http://localhost:3005/api/feedback/<id>
```

---

## 🔐 Security & RBAC notes

- All management endpoints are `admin`-only via `server/middleware/authorize.ts` (first-match-wins policy list).
- `GET /api/support/:id` uses a negative lookahead `(?!config|all)` in its RBAC regex so `GET /api/support/config` stays **public** and `/all` stays **admin**.
- New rules added this session:
  - `GET /api/(ecol|tentor-ratings|learning-path-feedback|feedback)/mine` → `AUTH`
  - `DELETE /api/(ecol|learning-path-feedback)/:id` → `admin`
  - `PUT|DELETE /api/tentor-ratings/:id` and `PUT|DELETE /api/feedback/:id` → `admin`
- All `/mine` reads filter by the authenticated `user.id` server-side (no client trust).
- `DELETE /api/support/:id` is double-guarded: UI hides the button for non-RESOLVED + handler returns `400`.
- Filter values are parameterized (`?` placeholders) — no SQL injection.

## ✅ Validation performed (2026-08-03)

- `tsc --noEmit`: **0 errors** in changed files (96 total = pre-existing `community/` baseline).
- **E2E script `qa_api_e2e_endpoints.sh`: 33/33 PASS** — public config, 401 unauth, 4× `/mine` reads, route-order check (`mine` ≠ tentorId), 201 creates, 409 duplicate guards, owner/admin/cross-owner ticket detail (200/200/403), filtered `/support/all`, learner DELETE → 403, admin deletes → 200, missing → 404, OPEN-ticket delete → 400, RESOLVED → 200.
- All QA data cleaned (0 rows in all tables).

## ⚠️ Pre-existing issue discovered (out of scope, flagged)

`POST /api/auth/register` fails with `column "referredby" of relation "users" does not exist` — the register handler writes a `referredBy` column that isn't in the DB schema. **Not caused by this work**; the E2E script seeds test learners directly to work around it. Recommend fixing in a future auth pass.
