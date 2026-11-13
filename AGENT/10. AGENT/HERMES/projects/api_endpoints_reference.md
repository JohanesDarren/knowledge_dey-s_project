# JagoAI School — Complete API Endpoint Reference

> **Generated:** 2026-08-04 via Hermes Agent
> **Source:** 16 route files across `darren` and `afdikk` branches
> **Save location:** `D:\1. ASET JAGOAI\10. AGENT\HERMES\projects\api_endpoints_reference.md`

All endpoints prefixed `/api/` unless noted. HTTP methods: **GET** (read), **POST** (create), **PUT** (update), **DELETE** (remove).

---

## 1. Auth & Sessions (`auth.routes.ts`, `authReset.routes.ts`)

User registration, login, password reset, and session management.

| Method | Endpoint | Auth | Description |
|:---|:---|:---|:---|
| POST | `/api/auth/google` | Public | Google OAuth sign-in / sign-up. Accepts `credential` from Google Identity Services. Returns JWT cookie + user object. |
| POST | `/api/auth/login` | Public | Email + password login. Returns session cookie + user object. |
| POST | `/api/auth/register` | Public | Register new learner account: `name`, `email`, `password`, optional `phone`, `referralCode`. Defaults role to `learner`, status `inactive` until email verified. |
| PUT | `/api/auth/ping` | User | Heartbeat ping to keep session alive. Called by `useHeartbeat` hook. |
| GET | `/api/auth/me` | User | Returns current authenticated user object (id, name, email, role, avatar, etc.). Frontend gate for all 3 dashboards. |
| POST | `/api/auth/logout` | User | Destroys current session, clears cookies. |
| POST | `/api/auth/support` | Public | Unauthenticated support request (locked-out users). Sends email to support team. |
| POST | `/api/auth/forgot-password` | Public | Sends password reset email with 6-digit token. |
| POST | `/api/auth/verify-reset-token` | Public | Validates the 6-digit reset token before allowing password change. |
| POST | `/api/auth/reset-password` | Public | Sets new password using verified reset token. |

---

## 2. Users (`users.routes.ts`)

User CRUD, notifications, attendance, GDPR, badges.

| Method | Endpoint | Auth | Description |
|:---|:---|:---|:---|
| GET | `/api/users` | Admin | List all users. Supports `?search=`, `?role=`, `?status=`, `?page=&limit=` query params. |
| POST | `/api/users` | Admin | Create new user (any role). Accepts `name`, `email`, `password`, `role`, `status`, `phone`, `bio`. |
| GET | `/api/users/:id` | Admin/Owner | Fetch single user profile with computed stats (enrollment count, avg grade, last login). |
| PUT | `/api/users/:id` | Admin/Owner | Update user: `name`, `email`, `phone`, `bio`, `role`, `status`, `avatar`, `expertise`, `bankName`, `bankAccountNumber`, `bankAccountHolder`. Tentor profile edit uses this. |
| DELETE | `/api/users/:id` | Admin | Soft-delete a user account. |
| GET | `/api/users/online` | Admin | Count of currently online users. |
| GET | `/api/users/active` | Admin | Users active in last 7 days with session count. |
| GET | `/api/users/activity-stats` | Admin | Aggregate: DAU, WAU, MAU, total users, conversion rates. |
| GET | `/api/users/:id/login-history` | Admin | Login timestamps + IP addresses for a user. |
| GET | `/api/users/:id/attendance` | Admin | Login streak, total logins, monthly breakdown. |
| GET | `/api/users/:id/badges` | Admin | Badges awarded to a user. |
| POST | `/api/users/:id/award-badge` | Admin | Grant a badge to a user manually. |
| POST | `/api/users/me/request-export` | User | GDPR data export request. |
| POST | `/api/users/me/request-deletion` | User | GDPR account deletion request. |

**Notifications:**

| Method | Endpoint | Auth | Description |
|:---|:---|:---|:---|
| GET | `/api/notifications` | Admin | All system notifications. |
| POST | `/api/notifications` | Admin | Send notification to specific user(s). |
| PUT | `/api/notifications/read-all` | Admin | Mark all admin notifications read. |
| PUT | `/api/notifications/:id` | Admin | Mark single notification read/unread. |
| DELETE | `/api/notifications/:id` | Admin | Delete a notification. |
| GET | `/api/users/:userId/notifications` | User | User's own notifications. |
| POST | `/api/users/:userId/notifications/read-all` | User | Mark all user notifications read. |
| PUT | `/api/users/:userId/notifications/:id` | User | Mark single notification read. |
| DELETE | `/api/users/:userId/notifications/:id` | User | Delete a notification. |

---

## 3. Courses (`courses.routes.ts`)

Course CRUD, modules, sections, enrollments, analytics, tags, categories, learning paths, AI modules.

| Method | Endpoint | Auth | Description |
|:---|:---|:---|:---|
| GET | `/api/courses` | Public | List published courses. Supports `?category=`, `?search=`, `?level=`, `?sort=`, `?page=`. |
| GET | `/api/courses/:id/authoring` | Tentor/Admin | Full course data with all modules/sections for editing. |
| GET | `/api/courses/:id/preview` | Public | Course landing page preview (unpublished courses for tentor). |
| POST | `/api/courses` | Tentor/Admin | Create new course: `title`, `description`, `categoryId`, `level`, `price`, `thumbnail`. |
| PUT | `/api/courses/:id` | Tentor/Admin | Update course metadata or module content. |
| PUT | `/api/courses/:id/status` | Admin | Change course status (draft → published → archived). |
| PUT | `/api/courses/:id/mentor` | Admin | Assign/reassign mentor to a course. |
| DELETE | `/api/courses/:id` | Admin | Hard-delete course and all related data. |
| PUT | `/api/courses/:id/soft-delete` | Admin | Archive course (recoverable). |
| PUT | `/api/courses/:id/restore` | Admin | Restore soft-deleted course. |
| PUT | `/api/courses/:id/tags` | Tentor/Admin | Set course tags (array of tag strings). |

**Modules & Sections:**

| Method | Endpoint | Auth | Description |
|:---|:---|:---|:---|
| PUT | `/api/courses/:id/modules/reorder` | Tentor | Reorder modules within a course. |
| POST | `/api/courses/:id/sections` | Tentor | Add a section (content block) to a course module. |
| PUT | `/api/courses/:id/sections/:sectionId` | Tentor | Update section content (text, video, quiz config). |
| DELETE | `/api/courses/:id/sections/:sectionId` | Tentor | Remove a section from a module. |
| POST | `/api/uploads/course-media` | Tentor | Upload course thumbnail/video (multer middleware). |

**Enrollments:**

| Method | Endpoint | Auth | Description |
|:---|:---|:---|:---|
| GET | `/api/courses/:id/enrollments` | Tentor/Admin | List enrolled learners with progress. Supports `?search=`, `?status=`, `?sort=`. |
| DELETE | `/api/courses/:id/enrollments/:userId` | Admin | Remove a learner from a course. |

**Invitations:**

| Method | Endpoint | Auth | Description |
|:---|:---|:---|:---|
| GET | `/api/courses/:id/invitations` | Tentor/Admin | List invitation links for a course. |
| POST | `/api/courses/:id/invitations` | Tentor/Admin | Generate invite link(s) with optional expiry. |

**Analytics & Reports:**

| Method | Endpoint | Auth | Description |
|:---|:---|:---|:---|
| GET | `/api/courses/:id/analytics` | Tentor/Admin | Per-course stats: enrollments, completions, avg grade, module completion rates, revenue. |
| GET | `/api/admin/reports/courses` | Admin | Cross-course analytics: top courses, revenue summary, completion funnel. |

**Categories, Tags & AI Modules:**

| Method | Endpoint | Auth | Description |
|:---|:---|:---|:---|
| GET | `/api/course-categories` | Public | List course categories. |
| POST | `/api/course-categories` | Admin | Create a category. |
| DELETE | `/api/course-categories/:id` | Admin | Delete a category. |
| GET | `/api/course-tags` | Public | List all tags. |
| POST | `/api/course-tags` | Admin | Create a tag. |
| DELETE | `/api/course-tags/:id` | Admin | Delete a tag. |
| GET | `/api/ai-modules` | Tentor | AI-generated module suggestions from external LLM. |

**Learning Paths:**

| Method | Endpoint | Auth | Description |
|:---|:---|:---|:---|
| GET | `/api/learning-paths` | Public | List published learning paths. |
| GET | `/api/learning-paths/:id` | Public | Single learning path with linked courses. |
| POST | `/api/learning-paths` | Admin | Create learning path: sequence of course IDs with prerequisites. |
| PUT | `/api/learning-paths/:id` | Admin | Update learning path courses/order. |
| DELETE | `/api/learning-paths/:id` | Admin | Delete learning path. |
| POST | `/api/learning-paths/:id/enroll` | Learner | Enroll in a learning path. |
| GET | `/api/users/:id/learning-path-enrollments` | Learner | User's learning path progress. |

---

## 4. Learner Actions (`learner.routes.ts`)

Enrollment, course progress, mentors, leaderboard, community.

| Method | Endpoint | Auth | Description |
|:---|:---|:---|:---|
| GET | `/api/users/:id/courses` | Learner | Learner's enrolled courses with progress %. Supports `?status=`, `?sort=`. |
| POST | `/api/courses/:courseId/enroll` | Learner | Enroll in a course. Deducts balance if paid. |
| POST | `/api/courses/:courseId/modules/:moduleId/complete` | Learner | Mark module as completed. Triggers certificate check. |
| POST | `/api/courses/:courseId/modules/:moduleId/quiz-attempt` | Learner | Submit quiz attempt. Returns score, correct answers, progress update. |
| GET | `/api/mentors` | Public | List all approved tentors/mentors. Supports `?sort=rating,sessions,fee`. |
| GET | `/api/leaderboard` | Public | Top learners by XP/points. |
| POST | `/api/invitations/:token/accept` | Learner | Accept course invitation via token. |
| POST | `/api/community/threads` | Learner | Create new forum thread. |
| POST | `/api/community/threads/:id/like` | Learner | Toggle like on a thread. |
| GET | `/api/community/threads/:threadId/messages` | Learner | Read thread messages (forum posts). |

---

## 5. Learner Profile (`learnerProfile.routes.ts`)

Profile, consultations, transactions, certificates, privacy, sessions, community messaging.

| Method | Endpoint | Auth | Description |
|:---|:---|:---|:---|
| PUT | `/api/users/:id/profile` | Owner | Update learner profile: `avatar`, `name`, `phone`, `bio`, `address`. |
| GET | `/api/users/:id/certificates` | Owner | User's earned certificates. |
| GET | `/api/users/:id/notes` | Owner | Personal study notes. |
| POST | `/api/users/:id/notes` | Owner | Create a personal note. |
| DELETE | `/api/users/:id/notes/:noteId` | Owner | Delete a note. |
| PUT | `/api/users/:id/password` | Owner | Change password (requires current password). |
| POST | `/api/users/:id/notifications/toggle` | Owner | Toggle notification preferences (email, push, in-app). |
| POST | `/api/users/:id/reset-ai-context` | Owner | Reset AI chat context/history. |
| PUT | `/api/users/:id/settings` | Owner | Update general settings (theme, language, timezone). |
| GET | `/api/users/:id/sessions` | Owner | Active login sessions list. |
| POST | `/api/users/:id/sessions/:sessionId/revoke` | Owner | Force-logout a session. |
| GET | `/api/users/:userId/consultations` | Owner | User's consultation/mentoring bookings. |
| GET | `/api/users/:userId/transactions` | Owner | Payment history (enrollments + consultations). |
| POST | `/api/consultations` | Learner | Book a consultation slot with a mentor. |
| GET | `/api/download/materi-pendukung` | Public | Download supporting materials PDF. |

**Community messaging (forum posts):**

| Method | Endpoint | Auth | Description |
|:---|:---|:---|:---|
| POST | `/api/community/threads/:threadId/messages` | User | Post a reply in a thread. |
| POST | `/api/community/messages/:messageId/upvote` | User | Upvote a message. |
| POST | `/api/community/messages/:messageId/react` | User | Add emoji reaction to a message. |
| POST | `/api/community/threads/:threadId/join` | User | Join/watch a thread. |
| POST | `/api/community/threads/:threadId/leave` | User | Unwatch a thread. |
| POST | `/api/community/threads/:threadId/read` | User | Mark thread as read. |
| GET | `/api/community/threads/:threadId/members` | User | List thread members/watchers. |
| POST | `/api/community/threads/:threadId/report` | User | Report a thread to moderators. |

---

## 6. Certificates & Reviews (`certificates.routes.ts`)

Certificate generation, verification, assignments, reviews, promotional system.

| Method | Endpoint | Auth | Description |
|:---|:---|:---|:---|
| GET | `/api/certificates` | Admin | List all issued certificates with filters. |
| POST | `/api/certificates/generate` | Admin/System | Generate certificate for a user after course completion. |
| GET | `/api/certificates/:id/render` | Public | HTML/PDF rendered certificate. |
| GET | `/api/certificates/verify/:id` | Public | Verify certificate authenticity (public verification page). |
| PUT | `/api/certificates/:id/revoke` | Admin | Revoke a certificate. |
| DELETE | `/api/certificates/:id` | Admin | Delete certificate record. |

**Assignments:**

| Method | Endpoint | Auth | Description |
|:---|:---|:---|:---|
| GET | `/api/assignments` | Tentor/Admin | List assignments with filters. |
| POST | `/api/assignments` | Tentor | Create new assignment (title, description, due date, max score). |
| PUT | `/api/assignments/:id` | Tentor | Update assignment. |
| DELETE | `/api/assignments/:id` | Tentor | Delete assignment. |
| GET | `/api/assignment-submissions` | Tentor | List student submissions. |
| PUT | `/api/assignment-submissions/:id` | Tentor | Grade/approve a submission. |

**Reviews:**

| Method | Endpoint | Auth | Description |
|:---|:---|:---|:---|
| GET | `/api/reviews` | Admin | All course reviews system-wide. |
| GET | `/api/courses/:id/reviews` | Public | Reviews for a specific course. |
| POST | `/api/reviews` | Learner | Submit course review (rating + text). |
| PUT | `/api/reviews/:id` | Admin | Moderate/edit a review. |
| DELETE | `/api/reviews/:id` | Admin | Remove a review. |

**Bad Words (content moderation):**

| Method | Endpoint | Auth | Description |
|:---|:---|:---|:---|
| GET | `/api/bad-words` | Admin | List banned words/phrases. |
| POST | `/api/bad-words` | Admin | Add a banned word. |
| DELETE | `/api/bad-words/:id` | Admin | Remove a banned word. |

**Promo & Affiliates:**

| Method | Endpoint | Auth | Description |
|:---|:---|:---|:---|
| GET | `/api/promo-codes` | Admin | List promo codes. |
| POST | `/api/promo-codes` | Admin | Create promo code (code, discount %, expiry, usage limit). |
| PUT | `/api/promo-codes/:id` | Admin | Update promo code. |
| DELETE | `/api/promo-codes/:id` | Admin | Delete promo code. |
| GET | `/api/affiliates` | Admin | List affiliate partners. |
| POST | `/api/affiliates` | Admin | Register affiliate. |
| PUT | `/api/affiliates/:id` | Admin | Update affiliate (commission rate, status). |
| DELETE | `/api/affiliates/:id` | Admin | Remove affiliate. |

---

## 7. Community & Forum (`community.routes.ts`)

Categories, threads, moderation.

| Method | Endpoint | Auth | Description |
|:---|:---|:---|:---|
| GET | `/api/community/categories` | Public | List forum categories. |
| POST | `/api/community/categories` | Admin | Create a category. |
| PUT | `/api/community/categories/:id` | Admin | Update category name/description. |
| DELETE | `/api/community/categories/:id` | Admin | Delete category (soft). |
| GET | `/api/community/threads` | Public | List threads. Supports `?category=`, `?sort=`, `?search=`. |
| PUT | `/api/community/threads/:id` | Admin/Author | Edit thread title/body. |
| DELETE | `/api/community/threads/:id` | Admin/Author | Delete thread (soft). |
| GET | `/api/community/reports` | Admin | Reported threads/messages. |
| DELETE | `/api/community/reports/:id` | Admin | Dismiss a report. |
| GET | `/api/community/flagged` | Admin | Flagged content queue. |
| PUT | `/api/community/flagged/:type/:id` | Admin | Resolve flagged content (approve/reject). |
| POST | `/api/uploads/community-media` | User | Upload image/file to a thread (multer middleware). |
| GET | `/api/tentor/consultations` | Admin | All consultations system-wide (used for AdminMentoring oversight). |
| PUT | `/api/tentor/consultations/:id/status` | Admin | Update consultation status. |

---

## 8. Mentoring & Consultations (`mentoring.routes.ts` — `afdikk` branch)

1-on-1 mentoring system: availability slots, bookings, consultations, ratings, notes, earnings.

**Mentor Registration:**

| Method | Endpoint | Auth | Description |
|:---|:---|:---|:---|
| POST | `/api/mentors/register` | User | Apply to become a mentor. Sets status to `PENDING_MENTOR`. Accepts `bio`, `expertise`, `cvUrl`, bank info. Notifies admins. |

**Availability Slots:**

| Method | Endpoint | Auth | Description |
|:---|:---|:---|:---|
| GET | `/api/tentor/slots` | Tentor | List own availability slots. |
| POST | `/api/tentor/slots` | Tentor | Create availability slot: `dayOfWeek`, `slotStart`, `slotEnd`, `sessionFee`, `maxBookings`. |
| PUT | `/api/tentor/slots/:id` | Tentor | Update a slot. |
| DELETE | `/api/tentor/slots/:id` | Tentor | Delete a slot. |
| PUT | `/api/tentor/availability` | Tentor | Bulk set weekly availability (SetAvailabilityModal). |
| GET | `/api/mentors/:id/slots` | Public | Available slots for a specific mentor. |
| GET | `/api/mentor-slots/:mentorName` | Public | Slots by mentor name (used in booking flow). |

**Consultation Lifecycle:**

| Method | Endpoint | Auth | Description |
|:---|:---|:---|:---|
| POST | `/api/consultations` | Learner | Book a consultation: picks a slot, sets topic + details. Status → `SCHEDULED`. |
| PUT | `/api/consultations/:id/status` | Tentor/Admin | Approve (`SCHEDULED` → `APPROVED`) or decline (`SCHEDULED` → `DECLINED`). Auto-generates meeting link on approval. |
| PUT | `/api/consultations/:id/cancel` | Owner/Tentor | Cancel consultation with optional `cancelReason`. |
| PUT | `/api/consultations/:id/reschedule` | Learner/Tentor | Move to a different slot. |
| PUT | `/api/consultations/:id/notes` | Tentor | Save mentor notes after session. Sets status → `COMPLETED`. |
| GET | `/api/consultations/:id/notes` | Owner/Tentor | Fetch mentor notes for a completed session. |
| PUT | `/api/consultations/:id/rating` | Learner | Rate a completed consultation: `stars` (1-5) + `feedback` text. |

**Earnings:**

| Method | Endpoint | Auth | Description |
|:---|:---|:---|:---|
| GET | `/api/tentor/earnings` | Tentor | Earnings dashboard: total, pending payout, transaction history. |

**Admin Mentor Management:**

| Method | Endpoint | Auth | Description |
|:---|:---|:---|:---|
| GET | `/api/admin/pending-mentors` | Admin | List users with `PENDING_MENTOR` status (name, email, bio, expertise, CV, created date). |
| PUT | `/api/admin/mentors/:id/approve` | Admin | Approve (`role` → `tentor`, `status` → `active`) or reject (`status` → `active`, no mentor role). Seeds notification to applicant. Accepts `{"action": "APPROVE"|"REJECT"}`. |

---

## 9. Support & Feedback (`support.routes.ts` + `feedback.routes.ts` — `darren` branch)

Complaint tickets, ECOL surveys, tentor ratings, platform & learning path feedback.

**Support Tickets:**

| Method | Endpoint | Auth | Description |
|:---|:---|:---|:---|
| GET | `/api/support/config` | Public | Returns support contact info: `whatsappNumber`, `supportEmail` from app settings. |
| POST | `/api/support` | User | Submit a support ticket: `subject`, `message`, `priority` (URGENT/NORMAL), `category`. |
| GET | `/api/support` | User | User's own ticket history. |
| GET | `/api/support/all` | Admin | All tickets system-wide. Supports `?status=`, `?priority=` filters. |
| PUT | `/api/support/:id` | Admin | Update ticket status (`OPEN`/`IN_PROGRESS`/`RESOLVED`) or add admin reply. Seeds notification to ticket owner on reply. |
| DELETE | `/api/support/:id` | Admin | Delete a resolved ticket. |

**Audit:**

| Method | Endpoint | Auth | Description |
|:---|:---|:---|:---|
| GET | `/api/audit-logs` | Admin | System audit log trail. |

**ECOL (End-of-Course Survey):**

| Method | Endpoint | Auth | Description |
|:---|:---|:---|:---|
| POST | `/api/ecol` | Learner | Submit ECOL survey: star ratings + JSON survey data. One submission per course (prevents duplicates). |
| GET | `/api/ecol/check/:courseId` | Learner | Check if user has already submitted ECOL for a course. Returns `{submitted: boolean}`. |
| GET | `/api/ecol/all` | Admin | All ECOL submissions with learner + course metadata. |

**Tentor Ratings:**

| Method | Endpoint | Auth | Description |
|:---|:---|:---|:---|
| POST | `/api/tentor-ratings` | Learner | Rate a tentor: `stars`, `teachingSkill`, `communication`, `helpfulness`, `feedback`. Prevents duplicate. |
| GET | `/api/tentor-ratings` | Admin | All tentor ratings. Add `?includeHidden=1` for unmoderated. |
| GET | `/api/tentor-ratings/:tentorId` | Tentor/Admin | Ratings scoped to a specific tentor with aggregated stats (Overall, Teaching, Communication, Helpfulness). |
| PUT | `/api/tentor-ratings/:id` | Admin | Moderate a rating (change status/hide). |

**Platform Feedback:**

| Method | Endpoint | Auth | Description |
|:---|:---|:---|:---|
| POST | `/api/platform-feedback` | User | Submit general platform feedback: `type` (bug/feature/other), `message`. |
| GET | `/api/platform-feedback` | Admin | All platform feedback. |
| PUT | `/api/platform-feedback/:id` | Admin | Admin reply or status update. |

**Learning Path Feedback:**

| Method | Endpoint | Auth | Description |
|:---|:---|:---|:---|
| POST | `/api/learning-path-feedback` | Learner | Submit learning path feedback: `rating`, `difficulty`, `recommend`. |
| GET | `/api/learning-path-feedback` | Admin | All learning path feedback. |

---

## 10. Events (`events.routes.ts`)

Live events, registration, participant management, tentor proposals.

| Method | Endpoint | Auth | Description |
|:---|:---|:---|:---|
| GET | `/api/events` | Public | List upcoming/published events. Supports `?search=`, `?type=`. |
| GET | `/api/events/:id` | Public | Single event detail with participant count. |
| POST | `/api/events` | Admin | Create event: `title`, `description`, `date`, `time`, `location`, `maxParticipants`, `price`, `thumbnail`. |
| PUT | `/api/events/:id` | Admin | Update event. |
| DELETE | `/api/events/:id` | Admin | Delete event. |
| POST | `/api/events/:id/register` | Learner | Register for event with payment proof upload (multer). |
| POST | `/api/events/:id/participants` | Admin | Manually add participant. |
| GET | `/api/events/registered` | Learner | User's registered events. |
| GET | `/api/events/history` | Learner | Past events attended. |
| GET | `/api/events/certificate/:participantId` | Learner | Event participation certificate. |
| GET | `/api/events/participants/:eventId` | Admin | Participant list for an event. |
| PUT | `/api/events/participants/:id/status` | Admin | Approve/reject participant registration. |
| DELETE | `/api/events/participants/:id` | Admin | Remove participant. |

**Tentor Event Proposals:**

| Method | Endpoint | Auth | Description |
|:---|:---|:---|:---|
| POST | `/api/tentor/event-proposals` | Tentor | Propose a new event (requires admin approval). |
| GET | `/api/tentor/event-proposals` | Tentor | List own proposals. |
| GET | `/api/tentor/events` | Tentor | Events the tentor is hosting/teaching. |
| GET | `/api/admin/event-proposals` | Admin | All tentor event proposals for review. |
| PUT | `/api/admin/event-proposals/:id/approve` | Admin | Approve proposal → creates live event. |
| PUT | `/api/admin/event-proposals/:id/reject` | Admin | Reject proposal with reason. |

---

## 11. Finance, Broadcast & Gamification (`finance.routes.ts`)

Transactions, broadcasts (push/email), gamification badges, app settings, email templates.

**Transactions:**

| Method | Endpoint | Auth | Description |
|:---|:---|:---|:---|
| GET | `/api/transactions` | Admin | All payment transactions. Supports `?status=`, `?type=`, `?dateRange=`. |
| POST | `/api/transactions` | Admin/System | Create transaction record (enrollment purchase, consultation payment, etc.). |
| PUT | `/api/transactions/:id` | Admin | Update transaction status (pending → paid → refunded). |
| DELETE | `/api/transactions/:id` | Admin | Delete transaction record. |

**Broadcasts:**

| Method | Endpoint | Auth | Description |
|:---|:---|:---|:---|
| GET | `/api/broadcasts` | Admin | List broadcast messages. |
| POST | `/api/broadcasts` | Admin | Send broadcast: `title`, `message`, `targetAudience` (all/learners/tentors/specific), `channel` (email/in-app/both). |
| PUT | `/api/broadcasts/:id` | Admin | Update scheduled broadcast. |
| DELETE | `/api/broadcasts/:id` | Admin | Cancel/delete broadcast. |

**Gamification:**

| Method | Endpoint | Auth | Description |
|:---|:---|:---|:---|
| GET | `/api/gamification/badges` | Admin | List all badges. |
| POST | `/api/gamification/badges` | Admin | Create badge: `name`, `icon`, `description`, `rarity`. |
| PUT | `/api/gamification/badges/:id` | Admin | Update badge. |
| DELETE | `/api/gamification/badges/:id` | Admin | Delete badge. |
| GET | `/api/badge-rules` | Admin | Auto-award rules (e.g., "Complete 5 courses → Gold Learner"). |
| POST | `/api/badge-rules` | Admin | Create badge rule: `badgeId`, `condition`, `threshold`. |
| PUT | `/api/badge-rules/:id` | Admin | Update rule. |
| DELETE | `/api/badge-rules/:id` | Admin | Delete rule. |

**Settings & Email:**

| Method | Endpoint | Auth | Description |
|:---|:---|:---|:---|
| GET | `/api/app-settings` | Admin | All app configuration: site name, logo, support contact, SMTP, payment gateway, etc. |
| PUT | `/api/app-settings` | Admin | Update app settings (key-value pairs). |
| GET | `/api/email-templates` | Admin | List email templates (welcome, reset, invoice, etc.). |
| PUT | `/api/email-templates/:tkey` | Admin | Update email template content. |

---

## 12. Tentor (`tentor.routes.ts`)

Tentor dashboard tools, stats, transactions, reviews, grading, bank accounts.

| Method | Endpoint | Auth | Description |
|:---|:---|:---|:---|
| GET | `/api/tentor/tools` | Tentor | Active AI tools available to the tentor. |
| PUT | `/api/tentor/tools` | Tentor | Enable/disable tools. |
| GET | `/api/tentor/stats` | Tentor | Dashboard stats: total students, courses, revenue, avg rating, session count. |
| GET | `/api/tentor/weekly-activity` | Tentor | Weekly breakdown: sessions, new enrollments, revenue by day. |
| GET | `/api/tentor/transactions` | Tentor | Own earnings/transaction history. |
| GET | `/api/tentor/requests` | Tentor | Pending requests from learners (join course, consultation, etc.). |
| PUT | `/api/tentor/requests/:id` | Tentor | Accept/reject a request. |
| GET | `/api/tentor/reviews` | Tentor | Reviews received on own courses. |
| PUT | `/api/tentor/reviews/:id/reply` | Tentor | Reply to a review. |

**Grading:**

| Method | Endpoint | Auth | Description |
|:---|:---|:---|:---|
| GET | `/api/grades` | Tentor | Student submissions to grade. Supports `?courseId=`, `?status=`. |
| PUT | `/api/grades/:id` | Tentor | Submit grade (score + feedback). |
| GET | `/api/gradings` | Tentor | List grading records (alternative endpoint). |
| PUT | `/api/gradings/:id` | Tentor | Update grading record. |

**Bank Account Requests:**

| Method | Endpoint | Auth | Description |
|:---|:---|:---|:---|
| POST | `/api/tentor/bank-account-requests` | Tentor | Request bank account change (for payouts). |
| GET | `/api/tentor/bank-account-requests` | Tentor | Own bank change requests. |
| GET | `/api/tentor/bank-info` | Tentor | Current bank account on file. |
| GET | `/api/admin/bank-account-requests` | Admin | All bank change requests for approval. |
| PUT | `/api/admin/bank-account-requests/:id/approve` | Admin | Approve bank change. |
| PUT | `/api/admin/bank-account-requests/:id/reject` | Admin | Reject bank change with reason. |

**AI Copilot:**

| Method | Endpoint | Auth | Description |
|:---|:---|:---|:---|
| POST | `/api/tentor/copilot` | Tentor | AI assistant for course content generation (calls external LLM). |

---

## 13. Content & Schools (`content.routes.ts`, `schools.routes.ts`, `quizzes.routes.ts`)

Articles, news, schools, quizzes.

**Content / Articles:**

| Method | Endpoint | Auth | Description |
|:---|:---|:---|:---|
| GET | `/api/trending-news` | Public | Trending AI news (external API aggregation). |
| GET | `/api/articles` | Public | List published articles. Supports `?category=`, `?search=`. |
| POST | `/api/articles` | Tentor/Admin | Publish article: `title`, `content`, `category`, `thumbnail`. |
| PUT | `/api/articles/:id` | Author/Admin | Update article. |
| DELETE | `/api/articles/:id` | Admin | Delete article. |

**Schools:**

| Method | Endpoint | Auth | Description |
|:---|:---|:---|:---|
| GET | `/api/schools` | Admin | List partner schools/institutions. |
| POST | `/api/schools` | Admin | Register a school: `name`, `address`, `contactEmail`, `contactPhone`. |
| PUT | `/api/schools/:id` | Admin | Update school info. |
| DELETE | `/api/schools/:id` | Admin | Remove school. |
| GET | `/api/schools/:id/stats` | Admin | School stats: enrolled learners, course completions, revenue. |

**Quizzes:**

| Method | Endpoint | Auth | Description |
|:---|:---|:---|:---|
| GET | `/api/quizzes` | Tentor/Admin | List quizzes. Supports `?courseId=`. |
| POST | `/api/quizzes` | Tentor | Create quiz: `title`, `questions` array (each with `text`, `options`, `correctIndex`, `points`). |
| PUT | `/api/quizzes/:id` | Tentor | Update quiz questions. |
| DELETE | `/api/quizzes/:id` | Tentor | Delete quiz. |

---

## Summary

| Domain | Endpoint Count | Branch |
|:---|:---|:---|
| Auth & Sessions | 10 | `darren` |
| Users & Notifications | 23 | `darren` |
| Courses & Learning Paths | 31 | `darren` |
| Learner Actions | 12 | `darren` |
| Learner Profile | 25 | `darren` |
| Certificates & Reviews | 22 | `darren` |
| Community & Forum | 13 | `darren` |
| Mentoring & Consultations | 17 | `afdikk` |
| Support & Feedback | 14 | `darren` |
| Events | 18 | `darren` |
| Finance, Broadcast, Gamification | 17 | `darren` |
| Tentor | 18 | `darren` |
| Content, Schools, Quizzes | 12 | `darren` |
| **Total** | **232** | |

---

> **Note on branch differences:**
> The `afdikk` branch (Hermes's workspace) has `mentoring.routes.ts` with the 1-on-1 consultation system. The `darren` branch (freebuff's workspace) has `feedback.routes.ts` + `support.routes.ts` with the Feedback & Complain module. The remaining 14 route files are shared across both branches. When merging, both `mentoring.routes.ts` and `feedback.routes.ts` must be imported in `server/index.ts` and their database migrations reconciled.
