# 📚 API Documentation: Feedback, Complain & Rating Module

**Module Owner:** Darren
**Project:** JagoAI School

This document serves as the central registry for all backend API endpoints built for the Feedback, Complain & Rating module. The endpoints are categorized by their feature domain and accurately reflect the current implementation (including Phase 5 updates).

---

## 1. Support & Complain System (`/api/support`)
Handles all learner and tentor complaint tickets, configuration for the Support Hub, and admin ticket management.

| Method | Endpoint | Auth Level | Description |
|:---|:---|:---|:---|
| **GET** | `/api/support/config` | Public | Returns support contact info (WhatsApp number, Support Email) from app settings. |
| **POST** | `/api/support` | Authenticated | User creates a new support ticket (subject, message, priority, category). |
| **GET** | `/api/support` | Authenticated | User fetches their own ticket history. |
| **GET** | `/api/support/all` | Admin | Fetches all tickets system-wide. |
| **PUT** | `/api/support/:id` | Admin | Update ticket status or add an admin reply. Automatically notifies the ticket owner. |
| **DELETE** | `/api/support/:id` | Admin | Permanently deletes a resolved ticket. |
| **GET** | `/api/audit-logs` | Admin | Retrieves system audit logs. |

---

## 2. ECOL (End-of-Course/Learning) Gateway (`/api/ecol`)
Manages the mandatory end-of-course surveys that act as a gateway before a learner can download their certificate.

| Method | Endpoint | Auth Level | Description |
|:---|:---|:---|:---|
| **POST** | `/api/ecol` | Authenticated | Learner submits their ECOL survey (star ratings, feedback, and JSON survey data). Prevents duplicate submissions per course. |
| **GET** | `/api/ecol/check/:courseId` | Authenticated | Returns a boolean indicating if the authenticated user has already submitted an ECOL for the specified course. |
| **GET** | `/api/ecol/all` | Admin | Fetches all ECOL submissions across the platform, including learner and course metadata. |

---

## 3. Tentor Ratings (`/api/tentor-ratings`)
Allows learners to rate individual tentors/mentors on multiple sub-dimensions (teaching skill, communication, helpfulness). Includes Phase 5 updates for Tentor dashboards.

| Method | Endpoint | Auth Level | Description |
|:---|:---|:---|:---|
| **POST** | `/api/tentor-ratings` | Authenticated | Learner submits a rating for a tentor. Prevents duplicate ratings by the same user for the same tentor. |
| **GET** | `/api/tentor-ratings` | Admin | Fetches all tentor ratings. Admins can append `?includeHidden=1` to see unmoderated/hidden ratings. |
| **GET** | `/api/tentor-ratings/:tentorId` | Tentor/Admin | **[Phase 5]** Fetches ratings scoped to a specific tentor (can only be accessed by the tentor themselves or an admin). Returns published reviews along with aggregated statistics (Overall, Teaching, Communication, Helpfulness). |
| **PUT** | `/api/tentor-ratings/:id` | Admin | Moderate a rating. Used to change the status of a review. |

---

## 4. Learning Path Feedback (`/api/learning-path-feedback`)
Feedback specific to structured learning paths, capturing difficulty and recommendation metrics.

| Method | Endpoint | Auth Level | Description |
|:---|:---|:---|:---|
| **POST** | `/api/learning-path-feedback` | Authenticated | Learner submits feedback for a learning path, including rating, difficulty, and a recommendation boolean. |
| **GET** | `/api/learning-path-feedback` | Admin | Fetches all learning path feedback across the platform. |

---

## 5. Platform Feedback (`/api/platform-feedback`)
General feedback about the JagoAI School platform itself (e.g., bug reports, feature requests).

| Method | Endpoint | Auth Level | Description |
|:---|:---|:---|:---|
| **POST** | `/api/platform-feedback` | Authenticated | Any authenticated user submits general platform feedback categorized by type. |
| **GET** | `/api/platform-feedback` | Admin | Fetches all platform feedback system-wide. |
| **PUT** | `/api/platform-feedback/:id` | Admin | Admin replies to a platform feedback entry or updates its status. |
