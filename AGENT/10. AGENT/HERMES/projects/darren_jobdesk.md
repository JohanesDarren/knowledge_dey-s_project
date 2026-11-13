# Darren's Jobdesk (from JagoAI School Breakdown)

Based on the whiteboard image, your assigned module is **4. Feedback, Complain, & Rating**. 

Here is a recommended phased execution plan to tackle these issues logically and efficiently:

## Phase 1: Core System & Requirements (Planning & Database)
*Before building the UI, ensure the database and core logic can handle all required data.*
*   **Database Schema:** Design tables/collections for `Complaints`, `Ratings`, `Feedbacks`, and `ECOL`.
*   **ECOL Requirement Logic:** Plan the logic for `Sebelum sertif harus isi ECOL` (Before getting a certificate, a user must fill out ECOL).

## Phase 2: Complain System Implementation
*Focus on building the channels where users can submit their issues.*
*   **Ticket:** Build the core ticketing system (create ticket, track status, resolve ticket).
*   **WA (WhatsApp):** Integrate WhatsApp API or link for users to complain via WA.
*   **Email:** Set up email integration for receiving and responding to complaints.
*   **Article:** Create an FAQ or Help Center article section to deflect common complaints.

## Phase 3: Rating & Feedback Implementation
*Focus on the user-facing rating and feedback mechanisms.*
*   **Rating (General):** Implement the core 5-star or general rating system.
*   **Rating Tentor:** Build the specific rating form for assessing tentors (tutors).
*   **Feedback Course / Learning Path:** Create forms for users to submit feedback after completing a course or learning path.
*   **ECOL Integration:** Implement the strict gateway: block certificate generation until the user submits their ECOL feedback.

## Phase 4: Admin Analytics & Dashboard
*Build the internal tools for the team to analyze the collected data.*
*   **Analisis Rating di Admin:** Create an admin dashboard to view, sort, and analyze all ratings.
*   **Analisis Mentor Masuk di Tentor:** Build the analytics view specifically for mentor/tentor performance based on the ratings received.

---

### Original Raw Task List
**Complain:**
* Ticket
* WA (WhatsApp)
* Email
* Article

**Feedback / Rating:**
* Rating
* Rating tentor
* Analisis rating di admin
* Analisis mentor masuk di tentor
* Feedback course / learning path
* Sebelum sertif harus isi ECOL
