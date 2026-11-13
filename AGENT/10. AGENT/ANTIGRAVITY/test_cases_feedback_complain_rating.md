# 🧪 Complete Test Cases: Feedback, Complain & Rating Module

**Module Owner:** Darren
**Project:** JagoAI School

This document outlines the comprehensive test cases for all features built across Phases 1 to 4. These test cases ensure that the system functions correctly from both the Learner and Admin perspectives, covering UI, backend logic, and security (RBAC).

---

## 1. Phase 2: Complain System (Support Hub)

> **Introduction:** This section validates the new "Support Hub" interface for Learners and the upgraded Ticket Desk for Admins. The goal is to ensure Learners can easily find help channels (WhatsApp, Email, FAQ) and submit categorized tickets, while Admins can effectively filter, manage, and resolve those tickets.

### 1.1 Learner UI: Support Hub Access & Navigation
- [ ] **Test 1.1.1:** Login as a Learner and navigate to "Pusat Bantuan". Verify the page loads correctly without console errors.
- [ ] **Test 1.1.2:** Verify all 4 channel cards are visible: Tiket Dukungan, WhatsApp, Email, Tiket Saya.
- [ ] **Test 1.1.3:** Click the WhatsApp card. Verify it opens a `wa.me` link with the correct phone number configured in Admin Settings.
- [ ] **Test 1.1.4:** Click the Email card. Verify it triggers a `mailto:` link.
- [ ] **Test 1.1.5:** Verify the FAQ accordion works. Expand and collapse all 5 questions successfully.
- [ ] **Test 1.1.6:** Switch language (ID <-> EN). Verify all texts in the Support Hub translate correctly and no raw keys are shown.

### 1.2 Learner UI: Submitting a Ticket
- [ ] **Test 1.2.1:** Submit a ticket with empty fields. Verify validation errors prevent submission.
- [ ] **Test 1.2.2:** Submit a valid ticket, selecting a specific `category` (e.g., TECHNICAL) and `priority`.
- [ ] **Test 1.2.3:** After submission, verify the ticket appears in the "Tiket Saya" tracker with status `Terbuka`.
- [ ] **Test 1.2.4:** Verify an in-app notification is sent to Admin(s) for the new ticket.

### 1.3 Admin UI: Ticket Desk Management
- [ ] **Test 1.3.1:** Login as Admin and navigate to "Tiket Dukungan" (`/api/support/all`).
- [ ] **Test 1.3.2:** Verify the new ticket appears in the list with the correct Category and Channel badges.
- [ ] **Test 1.3.3:** Use the Category filter dropdown. Verify the list filters correctly.
- [ ] **Test 1.3.4:** Reply to a ticket. Verify the Learner receives an in-app notification about the reply.
- [ ] **Test 1.3.5:** Resolve the ticket. Verify the `closedAt` timestamp is set and displayed, and status changes to `Selesai`.
- [ ] **Test 1.3.6:** Reopen a resolved ticket. Verify the `closedAt` timestamp is cleared.

### 1.4 Admin UI: Settings
- [ ] **Test 1.4.1:** Navigate to Admin Settings. Update the "Nomor WhatsApp Dukungan" field.
- [ ] **Test 1.4.2:** Return to Learner Support Hub and verify the WhatsApp link reflects the updated number.

---

## 2. Phase 3: Rating & Feedback (incl. ECOL Gateway)

> **Introduction:** This phase introduces the core feedback loops of the platform. These tests verify the reusable StarRating component, the various feedback forms (Tentor, Learning Path, Platform), and most importantly, the ECOL Gateway—a strict requirement that blocks certificate downloads until the learner completes their end-of-course survey.

### 2.1 ECOL Gateway (Certificate Blocking)
- [ ] **Test 2.1.1:** Complete a course to 100% as a Learner.
- [ ] **Test 2.1.2:** Navigate to the Course Detail page and click "Unduh Sertifikat" on the certificate card *without* submitting ECOL.
- [ ] **Test 2.1.3:** Verify the backend returns `403` with `code: 'ECOL_REQUIRED'`.
- [ ] **Test 2.1.4:** Verify the ECOL Modal automatically pops up for the user.

### 2.2 ECOL Modal Submission
- [ ] **Test 2.2.1:** In the ECOL modal, try submitting without the mandatory "Overall Rating". Verify validation stops submission.
- [ ] **Test 2.2.2:** Fill out all star ratings (Overall, Content, Instructor, Platform) and submit.
- [ ] **Test 2.2.3:** Verify the backend accepts the submission (`201 Created`).
- [ ] **Test 2.2.4:** Verify that immediately after a successful ECOL submission, the certificate auto-downloads (renders successfully with `200 OK`).
- [ ] **Test 2.2.5:** Try submitting ECOL again for the same course. Verify the backend returns `409 Conflict` and the UI shows an "Already Submitted" banner.

### 2.3 Tentor Rating
- [ ] **Test 2.3.1:** From Course Detail (for a course with a mentor) or Course Player completion prompt, click "Nilai Tentor".
- [ ] **Test 2.3.2:** Submit a rating including sub-dimensions (teaching skill, communication, helpfulness). Verify successful submission (`201`).
- [ ] **Test 2.3.3:** Try rating the same tentor in the same course again. Verify the `409 Conflict` duplicate prevention works.

### 2.4 Learning Path & Platform Feedback
- [ ] **Test 2.4.1:** Go to Learning Paths. Click "Beri Feedback" on an enrolled path. Submit rating, difficulty, and recommendation toggle. Verify success.
- [ ] **Test 2.4.2:** Go to Learner Settings -> "Feedback & Dukungan". Submit a Platform Feedback with category chips. Verify success.

---

## 3. Phase 4: Admin Analytics & Moderation

> **Introduction:** The final layer gives Admins full visibility and control over all submitted feedback. These tests confirm that the dashboards display accurate, aggregated data, that moderation tools (like hiding abusive reviews) function properly and update the aggregates, and that Admins can reply to general feedback.

### 3.1 Admin Analytics: Mentor (Tentor) Tab
- [ ] **Test 3.1.1:** Login as Admin, go to "Analitik". View the "Analisis Mentor" tab.
- [ ] **Test 3.1.2:** Verify KPIs (total tentors, total ratings, overall avg) reflect only `PUBLISHED` ratings.
- [ ] **Test 3.1.3:** Verify the recharts bar chart renders correctly.
- [ ] **Test 3.1.4:** Click on a Tentor to open the drill-down modal. Verify the modal shows individual ratings.

### 3.2 Moderation (Hide/Restore Ratings)
- [ ] **Test 3.2.1:** Inside the Tentor drill-down modal, click the action to "Hide" a rating. Verify the status badge changes.
- [ ] **Test 3.2.2:** Close the modal and check the main Tentor aggregates table. Verify the aggregate averages have updated (since they should only count `PUBLISHED` ratings).
- [ ] **Test 3.2.3:** Re-open the modal. The hidden rating should still be visible to Admins (thanks to `?includeHidden=1`). Restore the rating and verify aggregates update again.

### 3.3 Admin Analytics: ECOL Submissions
- [ ] **Test 3.3.1:** Switch to the ECOL Submissions tab.
- [ ] **Test 3.3.2:** Verify the ECOL submission made in Test 2.2.2 appears in the table with correct sub-scores and parsed JSON survey data chips.

### 3.4 Admin Analytics: Feedback & Complaints
- [ ] **Test 3.4.1:** Switch to the Feedback & Complaints tab.
- [ ] **Test 3.4.2:** Locate the Platform Feedback submitted in Test 2.4.2.
- [ ] **Test 3.4.3:** Click to reply to the platform feedback. Submit a reply.
- [ ] **Test 3.4.4:** Verify the status changes to `REPLIED` and the reply text is persisted.
- [ ] **Test 3.4.5:** Locate the Learning Path feedback. Verify the "Mudah/Sedang/Sulit" difficulty badges render correctly regardless of language mode.

---

## 4. Security & Access Control (RBAC)

> **Introduction:** This critical section ensures that sensitive API endpoints are properly locked down. It verifies that Learners cannot access Admin-only data (like system-wide analytics or hidden reviews), preventing privilege escalation and data leaks.

### 4.1 RBAC Verification
- [ ] **Test 4.1.1:** As a Learner, attempt to hit `GET /api/ecol`. Verify it returns `403 Forbidden`.
- [ ] **Test 4.1.2:** As a Learner, attempt to hit `GET /api/tentor-ratings/1?includeHidden=1`. Verify it returns `200` but the payload **does NOT** include any hidden ratings (RBAC server-side gating ensures they only see `PUBLISHED`).
- [ ] **Test 4.1.3:** As an Unauthenticated user, attempt to hit `POST /api/feedback`. Verify `401 Unauthorized`.
- [ ] **Test 4.1.4:** As a Learner, attempt to hit `GET /api/support/all`. Verify `403 Forbidden`.
