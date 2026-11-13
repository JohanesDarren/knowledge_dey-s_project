# JagoAI — Database Schema Overview

> Generated from the **live database** (2026-08-06) · PostgreSQL · database `jago_ai_school`
> **84 tables** · **0 foreign-key constraints** (all joins are application-level by column naming — see Notes)

Open `jagoai-db-schema-viewer.html` next to this file to see the diagrams rendered in the browser (or the PNGs below / paste the Mermaid code into mermaid.live).

---

## 📊 Diagram A — Core: Users, Mentoring, Courses, Learning, Gamification

![Diagram A](jagoai-db-schema-diagram-A.png)

```mermaid
erDiagram
    SCHOOLS ||--o{ USERS : "schoolId"
    USERS ||--o{ CONSULTATIONS : "mentorId / userId"
    USERS ||--o{ CONSULTATION_SLOTS : "mentorId"
    USERS ||--o{ MENTOR_BLOCKED_DAYS : "mentor_id"
    USERS ||--o{ TRANSACTIONS : "userEmail / username"
    USERS ||--o{ COURSE_ENROLLMENTS : "userId"
    USERS ||--o{ COURSE_REVIEWS : "userId"
    USERS ||--o{ USER_COURSE_PROGRESS : "userId"
    USERS ||--o{ NOTIFICATIONS : "userId"
    USERS ||--o{ USER_BADGES : "userId"
    USERS ||--o{ QUIZ_SESSIONS : "userId"
    USERS ||--o{ QUIZ_ATTEMPTS : "userId"
    USERS ||--o{ ASSIGNMENT_SUBMISSIONS : "userId"
    COURSES ||--o{ COURSE_SECTIONS : "courseId"
    COURSES ||--o{ COURSE_MODULES : "courseId"
    COURSES ||--o{ COURSE_ENROLLMENTS : "courseId"
    COURSES ||--o{ COURSE_REVIEWS : "courseId"
    COURSES ||--o{ ASSIGNMENTS : "courseId"
    COURSES ||--o{ USER_COURSE_PROGRESS : "courseId"
    COURSE_SECTIONS ||--o{ COURSE_MODULES : "sectionId"
    COURSE_MODULES ||--o{ MODULE_QUESTIONS : "moduleId"
    COURSE_MODULES ||--o{ QUIZ_SESSIONS : "moduleId"
    ASSIGNMENTS ||--o{ ASSIGNMENT_SUBMISSIONS : "assignmentId"
    QUIZ_SESSIONS ||--o{ QUIZ_ATTEMPTS : "sessionId"
    QUIZ_ATTEMPTS ||--o{ QUIZ_ATTEMPT_ANSWERS : "attemptId"
    LEARNING_PATHS ||--o{ LEARNING_PATH_COURSES : "pathId"
    LEARNING_PATHS ||--o{ LEARNING_PATH_ENROLLMENTS : "pathId"
    LEARNING_PATH_COURSES }o--|| COURSES : "courseId"
    GAMIFICATION_BADGES ||--o{ USER_BADGES : "badgeId"
    DAILY_QUESTS ||--o{ USER_QUEST_PROGRESS : "questId"

    USERS {
        string id PK
        string email
        string name
        string role
        string school_id FK
        int points
        int level
        int reputation
        string cv_url
        string reject_reason
    }
    CONSULTATIONS {
        string id PK
        string user_id FK
        string mentor_id FK
        string target_name
        string status
        string session_date
        string session_time
        int price
        bool is_paid
        json student_rating
    }
    CONSULTATION_SLOTS {
        string id PK
        string mentor_id FK
        int day_of_week
        time slot_start
        time slot_end
        int session_fee
        bool is_active
    }
    MENTOR_BLOCKED_DAYS {
        string id PK
        string mentor_id FK
        date block_date
        time block_start
        time block_end
        text reason
    }
    TRANSACTIONS {
        string id PK
        string reference_id
        string user_email
        string course_id
        int gross_amount
        string status
    }
    COURSES {
        string id PK
        string title
        string category
        string mentor_id FK
        int price
        string level
        bool is_deleted
    }
    COURSE_SECTIONS {
        string id PK
        string course_id FK
        string title
        int sequence
    }
    COURSE_MODULES {
        string id PK
        string course_id FK
        string section_id FK
        string title
        string type
        int passing_score
        bool is_preview
    }
    MODULE_QUESTIONS {
        string id PK
        string module_id FK
        text question
        text options
        int answer_index
    }
    COURSE_ENROLLMENTS {
        string id PK
        string user_id FK
        string course_id FK
        string status
    }
    COURSE_REVIEWS {
        string id PK
        string user_id FK
        string course_id FK
        int rating
        text review_text
    }
    USER_COURSE_PROGRESS {
        string id PK
        string user_id FK
        string course_id FK
        string module_id
    }
    ASSIGNMENTS {
        string id PK
        string course_id FK
        string title
        string type
        int time_limit
    }
    ASSIGNMENT_SUBMISSIONS {
        string id PK
        string assignment_id FK
        string user_id FK
        int score
        string status
    }
    QUIZ_SESSIONS {
        string id PK
        string user_id FK
        string course_id FK
        string module_id FK
    }
    QUIZ_ATTEMPTS {
        string id PK
        string user_id FK
        string course_id FK
        string module_id FK
        int final_score
        bool passed
    }
    QUIZ_ATTEMPT_ANSWERS {
        string id PK
        string attempt_id FK
        string question_id
        string answer
    }
    LEARNING_PATHS {
        string id PK
        string title
        string level
        string status
    }
    LEARNING_PATH_COURSES {
        string id PK
        string path_id FK
        string course_id FK
        int order_index
    }
    LEARNING_PATH_ENROLLMENTS {
        string id PK
        string path_id FK
        string user_id FK
    }
    GAMIFICATION_BADGES {
        string id PK
        string name
        int points_required
    }
    USER_BADGES {
        string id PK
        string user_id FK
        string badge_id FK
    }
    DAILY_QUESTS {
        string id PK
        string title
        int xp_reward
    }
    USER_QUEST_PROGRESS {
        string id PK
        string user_id FK
        string quest_id FK
    }
    NOTIFICATIONS {
        int id PK
        string user_id FK
        string title
        text message
        bool is_read
        string type
    }
```

---

## 📊 Diagram B — Community, Events, Certification, Finance, Support

![Diagram B](jagoai-db-schema-diagram-B.png)

```mermaid
erDiagram
    USERS ||--o{ COMMUNITY_THREADS : "authorId"
    USERS ||--o{ COMMUNITY_MESSAGES : "userId"
    USERS ||--o{ EVENT_PARTICIPANTS : "userId"
    USERS ||--o{ CERT_ENROLLMENTS : "userId"
    USERS ||--o{ CERTIFICATES : "userId"
    USERS ||--o{ SUPPORT_TICKETS : "userId"
    USERS ||--o{ PLATFORM_FEEDBACK : "userId"
    COMMUNITY_CATEGORIES ||--o{ COMMUNITY_THREADS : "category"
    COMMUNITY_THREADS ||--o{ COMMUNITY_MESSAGES : "threadId"
    COMMUNITY_MESSAGES ||--o{ COMMUNITY_MESSAGES : "parentId (reply)"
    COMMUNITY_THREADS ||--o{ COMMUNITY_VOTES : "targetId"
    COMMUNITY_MESSAGES ||--o{ COMMUNITY_VOTES : "targetId"
    EVENTS ||--o{ EVENT_PARTICIPANTS : "eventId"
    EVENTS ||--o{ EVENT_SPEAKERS : "eventId"
    LEARNING_PATHS ||--o{ EVENTS : "learningPathId"
    CERT_PARTNERS ||--o{ CERT_PROGRAMS : "partnerId"
    CERT_PROGRAMS ||--o{ CERT_BATCHES : "programId"
    CERT_PROGRAMS }o--|| LEARNING_PATHS : "learningPathId"
    CERT_BATCHES ||--o{ CERT_ENROLLMENTS : "batchId"
    CERT_ENROLLMENTS ||--o{ CERTIFICATES : "certId"
    CERTIFICATES ||--o{ CERTIFICATE_TEMPLATES : "templateId"
    COURSES ||--o{ CERTIFICATES : "courseId"
    SCHOOLS ||--o{ SUPPORT_TICKETS : "schoolId"
    SCHOOLS ||--o{ USERS : "schoolId"

    COMMUNITY_THREADS {
        string id PK
        string title
        string category FK
        string author_id FK
        string course_id FK
        int likes
        string status
    }
    COMMUNITY_MESSAGES {
        string id PK
        string thread_id FK
        string user_id FK
        string parent_id FK
        text content
        bool is_answer
    }
    COMMUNITY_VOTES {
        string id PK
        string user_id FK
        string target_type
        string target_id
        int value
    }
    COMMUNITY_CATEGORIES {
        string id PK
        string name
    }
    EVENTS {
        string id PK
        string title
        string date
        string mentor_name
        string status
        string type
    }
    EVENT_PARTICIPANTS {
        string id PK
        string event_id FK
        string user_id FK
        string name
        string email
        string status
    }
    EVENT_SPEAKERS {
        string id PK
        string event_id FK
        string name
    }
    CERT_PARTNERS {
        string id PK
        string name
    }
    CERT_PROGRAMS {
        string id PK
        string partner_id FK
        string learning_path_id FK
        string title
        int price
        string status
    }
    CERT_BATCHES {
        string id PK
        string program_id FK
        string status
    }
    CERT_ENROLLMENTS {
        string id PK
        string user_id FK
        string batch_id FK
        string cert_id FK
        string status
        string payment_status
    }
    CERTIFICATES {
        string id PK
        string user_id FK
        string program_id FK
        string course_id FK
        string status
        string grade
    }
    CERTIFICATE_TEMPLATES {
        string id PK
        string name
    }
    SUPPORT_TICKETS {
        string id PK
        string user_id FK
        string school_id FK
        string subject
        string status
        string priority
    }
    PLATFORM_FEEDBACK {
        string id PK
        string user_id FK
        string category
        int rating
        text feedback_text
    }
```

---

## 🗂️ All 84 tables by domain (row counts from live DB)

| Domain | Tables (rows) |
|---|---|
| **Users & Auth** | `users` (13) · `user_sessions` (229) · `user_login_history` (14) · `password_resets` (0) · `schools` (0) · `affiliates` (0) · `bank_account_requests` (0) |
| **Mentoring** ⭐ | `consultations` (11) · `consultation_slots` (0) · `mentor_blocked_days` (2) · `tentor_ratings` (0) |
| **Finance** | `transactions` (3) · `promo_codes` (0) · `ecol_submissions` (0) |
| **Courses** | `courses` (4) · `course_categories` (0) · `course_sections` (4) · `course_modules` (12) · `module_questions` (62) · `course_enrollments` (0) · `course_reviews` (0) · `course_notes` (0) · `course_invitations` (0) · `course_tags` (0) · `course_tag_map` (0) · `user_course_progress` (0) · `assignments` (0) · `assignment_criteria` (0) · `assignment_submissions` (0) · `submission_criteria_results` (0) · `quiz_sessions` (0) · `quiz_attempts` (0) · `quiz_attempt_answers` (0) |
| **Learning Paths** | `learning_paths` (4) · `learning_path_courses` (4) · `learning_path_enrollments` (0) · `learning_path_feedback` (0) · `learning_path_side_quests` (0) · `learning_path_side_quest_questions` (0) · `learning_path_side_quest_completions` (0) |
| **Events** | `events` (10) · `event_participants` (0) · `event_speakers` (0) · `event_schedules` (0) · `event_proposals` (0) |
| **Community / Discussion** | `community_categories` (0) · `community_threads` (0) · `community_messages` (0) · `community_thread_members` (0) · `community_thread_reads` (0) · `community_favorites` (0) · `community_votes` (0) · `community_reports` (0) · `community_edit_history` (0) · `community_tags_meta` (8) · `dm_messages` (0) · `poll_votes` (0) · `tag_subscriptions` (0) · `user_follows` (0) · `forum_settings` (16) |
| **Certification** | `cert_partners` (0) · `cert_programs` (0) · `cert_batches` (0) · `cert_batch_sessions` (0) · `cert_enrollments` (0) · `certificates` (0) · `certificate_templates` (0) |
| **Gamification** | `gamification_badges` (5) · `user_badges` (8) · `badge_rules` (0) · `daily_quests` (5) · `user_quest_progress` (0) · `reputation_events` (0) · `reputation_log` (0) |
| **Notifications & Support** | `notifications` (252) · `support_tickets` (0) · `platform_feedback` (0) · `email_templates` (1) · `broadcasts` (0) |
| **Content / Misc** | `articles` (0) · `ai_tools` (0) · `trending_news` (0) · `bookmark_folders` (0) |
| **System** | `app_settings` (0) · `schema_migrations` (3) · `audit_logs` (550) · `mod_audit_log` (0) · `rate_limits` (6) · `bad_words` (0) |

---

## 📝 Notes

1. **No foreign-key constraints** — all 84 tables have `id` PKs, but **zero `FOREIGN KEY` constraints** in the database. Relationships are enforced/joined at the application level by naming convention (`userId`, `courseId`, `mentorId`, …). The diagrams above mark these as `FK` for readability only — they are **inferred**, not DB-enforced.
2. **Column casing is mixed** — some tables use camelCase (`mentorId`, `sessionFee`), others snake_case (`mentor_id`, `block_date`), and Postgres folds unquoted identifiers to lowercase. The app normalizes this at runtime via `server/db/pg/columnCase.generated.ts` (313 entries).
3. **IDs are strings** (`character varying`) — generated client-side (`genId()`), not DB sequences. Exceptions: `notifications.id` (integer), `user_sessions`, `rate_limits`.
4. **Empty tables = new modules** — Certification, Community, Quiz, Assignment, Event-schedule and Learning-path-side-quest tables exist but hold 0 rows (schema from the latest merges; not yet in active use). Mentoring, Courses, Events, Notifications, Gamification are live.
5. **Mentoring module** (⭐) is the newest live domain: `consultations` carries the full lifecycle (`status`, `price`, `is_paid`, `student_rating` JSONB, cancel/refund fields); `consultation_slots` + `mentor_blocked_days` drive availability.
