# Product Requirements Document (PRD): Legacy Intercessor

**Project:** Legacy Intercessor (Prayer & Praise Management Platform) · **Church:** Legacy Sukawarna, GBI Aruna, Bandung · **Version:** v1.0 · **Status:** Draft

## Document Info

| Field | Value |
| --- | --- |
| Project Name | Legacy Intercessor |
| Version | v1.0 |
| Status | Draft |
| Author | Darren |
| Team | Legacy Sukawarna Intercessor Team |
| Created | 25/10/2026 |
| Last Updated | 25/10/2026 |
| Target Launch | 31/10/2026 (first full live use at the Saturday 17:00 service) |

---

## 1. Overview

### 1.1 Problem Statement

Intercessors at Legacy Sukawarna collect prayer requests and praise reports for the Saturday 17:00 service at GBI Aruna in spreadsheets. Each week they read every new row, summarize it by hand, rebuild the slide design, and export it for the church videotron. This work repeats every service, it is error-prone, and urgent needs can be missed before the service starts. There is no shared record of who followed up with whom, and the four intercessors on the prayer booth are coordinated informally.

**Core Pain Points:**

- Weekly manual summarizing of spreadsheet rows into slides, repeated every service.
- Urgent prayer requests are not flagged or tracked, so they get buried in long lists.
- No structured record of follow-up with people who have urgent needs (condition, updates, dates).
- Sorting by date, category, gender, or urgency is awkward in a spreadsheet, especially on a phone.
- Prayer booth duty for the four intercessors is not scheduled in one visible place.

### 1.2 Proposed Solution

Legacy Intercessor is a responsive web app, installable to the home screen as a PWA, that centralizes prayer requests and praise reports. Intercessors enter and sort records, use AI to summarize them by category, review the summaries, and generate ready-to-display slides from templates. Slides are exported as PNG or PDF for the videotron. The app also tracks urgent follow-ups, shows a dashboard with deadlines, and publishes the prayer booth roster.

### 1.3 Value Proposition

| For | Who have | We offer | Unlike | Because |
| --- | --- | --- | --- | --- |
| The lead intercessor and the 4 intercessors | Weekly manual summarizing and slide rebuilding | Legacy Intercessor | Spreadsheets plus manual slide design | Records, summaries, slides, and roster live in one place, and export takes minutes |

### 1.4 Competitive Landscape

| Competitor | Strengths | Weaknesses | Our Differentiation |
| --- | --- | --- | --- |
| Spreadsheet (Excel / Google Sheets) | Free, familiar, flexible | Manual summaries, no urgency workflow, no slide output, weak on mobile | Purpose-built workflow from entry to slide export |
| Generic church management suites | Broad member and event features | Heavy, costly to configure, not built around intercession or videotron slides | Focused on intercession, lightweight, tailored to our templates |
| Design tools (Canva and similar) | Strong visual design | No structured data, no sorting, slides rebuilt by hand each week | Data-driven slides generated from the records |

**Positioning Statement:**

> Legacy Intercessor is a prayer and praise management app for church intercessors who need to organize requests, follow up on urgent needs, and publish clear slides every Saturday. Unlike spreadsheets that require manual summarizing each week, it turns the records into presentable slides in minutes.

### 1.5 Monetization Model

**Model:** N/A, Internal Tool (church ministry, no charge). Revisit only if other churches later adopt the product.

Because there are no paid tiers, feature gating and paywall requirements do not apply in v1.0.

### 1.6 Assumptions

| ID | Assumption | Impact if Wrong | Verify By |
| --- | --- | --- | --- |
| A-01 | Intercessors use smartphones (Android or iOS) with a modern browser | Mobile layouts become the priority; a desktop-first UI would need rework | Short survey of the 4 intercessors |
| A-02 | The videotron accepts 16:9 PNG or PDF files | Export format or resolution changes | Church media team |
| A-03 | Internet is available on Saturdays before the service | Pre-service preparation fails; offline write queue becomes P1 | Test at GBI Aruna on a Saturday |
| A-04 | Team is 1 full-stack developer plus 1 designer for about 8 weeks | Scope must shrink or the timeline moves | Confirm with the lead intercessor |
| A-05 | An LLM API with pay-per-use billing is acceptable to the church | Need a self-hosted model or manual summaries only | Church leadership approval |
| A-06 | 'Gender' means the requester's gender (male, female, not specified) | Sorting and grouping logic changes | Confirm (see Q-03) |
| A-07 | Requesters agree to have their request shown on the videotron when asked | Consent process must be built before any display | Church leadership |

---

## 2. Goals & Success Metrics

### 2.1 Goals (In Scope)

- [ ] Every prayer request and praise report for each service is recorded in the app, and the spreadsheet is retired as the source of truth by 12/12/2026.
- [ ] Preparing the slide set for a service takes 30 minutes or less (baseline measured during the 05/12/2026 shadow run).
- [ ] Each service has a ready-to-display PNG or PDF export, and the slide deadline is visible on the dashboard.
- [ ] Every urgent prayer request has a logged follow-up status within 7 days of entry.
- [ ] The prayer booth roster for each Saturday is published at least 3 days before the service, with 0 uncovered shifts.
- [ ] The app installs to the home screen on Android and iOS and works at mobile widths (360px and up).

### 2.2 Non-Goals (Out of Scope)

- Full member database or pastoral counseling records. The app holds only what intercession needs.
- Payments, donations, or any paid tier.
- Public feed or public display of raw records. Only approved slides are shown on the videotron.
- Automated WhatsApp broadcasts in v1.0 (planned for a later phase).
- Multi-church (SaaS) support. The app is built for Legacy Sukawarna first.
- Native app store releases. The PWA is the mobile app in v1.0.
- Replacing the church's wider management or giving systems.

### 2.3 MVP Boundary

**Inside MVP (must be complete before go-live):**

| Feature | Why It Is in MVP |
| --- | --- |
| Authentication and roles (admin, intercessor, viewer) | Gate for all data; protects sensitive prayer content |
| Dashboard with urgency count, slide deadline, and next booth duty | Daily entry point for the intercessors |
| Prayer request CRUD with urgency flag | Core feature from the brief |
| Praise report CRUD | Core feature from the brief |
| Sort and filter by date, category, gender, and priority | Core need for summarizing and finding records |
| AI summary by category, with human review | Core feature from the brief |
| Slide generation from prayer and praise templates, with PNG and PDF export | Replaces the weekly manual design work |
| Urgent follow-up log (approach status) | Core feature from the brief |
| Prayer booth scheduling for the 4 intercessors | Core feature from the brief |
| Responsive layout and PWA install | Needed for mobile use at the booth |

**Outside MVP (deferred):**

| Feature | Why Deferred | Target |
| --- | --- | --- |
| CSV import of old spreadsheet rows | Manual entry is acceptable for the pilot | Post-launch |
| Public QR submission form for members | Needs consent wording and a moderation flow first | Post-launch |
| WhatsApp and push reminders | Nice-to-have; 4 people can be reminded directly | Post-launch |
| Offline write queue | Depends on confirming venue connectivity (A-03) | Post-launch |
| Google sign-in | Email and password is enough for 4 intercessors | Post-launch |
| Dark mode | Not required by the brief | Later |

> **MVP rule:** Any new feature that appears during development goes to the post-launch backlog unless the lead intercessor approves it in writing, with a clear trade-off.

### 2.4 Product Metrics (Business KPI)

| Metric | Baseline | Target (30 days) | Target (90 days) | How to Measure |
| --- | --- | --- | --- | --- |
| Weekly active intercessors | 0 | 4 of 4 | 4 of 4 | App event tracking |
| Records entered in app vs spreadsheet | 0% | 80% | 100% | Count of records per service |
| Slide prep time per service | Measured in shadow run | 45 min or less | 30 min or less | Saturday checklist |
| Urgent requests with follow-up logged within 7 days | 0% | 80% or more | 95% or more | Query on follow\_ups |
| Booth shifts covered | Informal | 100% | 100% | Roster vs shifts |
| AI summaries approved without major edits | N/A | 70% or more | 85% or more | Edit history |

### 2.5 Technical Metrics (Engineering KPI)

| Metric | Target | How to Measure |
| --- | --- | --- |
| API response time (p50) | Under 150 ms | Structured request logs |
| API response time (p95) | Under 500 ms | Structured request logs |
| Slide export time (p95, 20 slides) | Under 10 s | Export job timing log |
| Export success rate | 99% or more | Export job status |
| AI summary response (p95) | Under 15 s, with fallback | AI call log |
| PWA Lighthouse score (performance and PWA) | 90 or more | Lighthouse CI |
| Frontend error rate | Under 0.5% of sessions | Sentry |
| Backend unit test coverage | Over 70% | go test -cover |
| Build success rate (CI) | Over 95% | GitHub Actions |
| Uptime during service window (Sat 16:00–19:00 WIB) | 99.9% or more | Uptime monitor |
| Database recovery point objective | 24 hours or less | Restore drill |

---

## 3. User & Stakeholder

### 3.1 Target Users

**Persona 1: Lead Intercessor (Admin)**

```
Name         : Lead Intercessor (name to be confirmed)
Age          : 35-55
Role         : Church volunteer leader who coordinates the intercessor team
Tech Savvy   : Medium
Goals        : Publish accurate, clear slides every Saturday with minimal effort
Frustrations : Copying and summarizing spreadsheet rows by hand; last-minute changes
Device       : Android phone and a laptop
Context      : Thursday to Saturday prep; approves summaries and exports slides
```

**Persona 2: Intercessor (Member of the prayer team)**

```
Name         : Intercessor 1 to 4
Age          : 25-60
Role         : Records requests, follows up with people, stands at the prayer booth
Tech Savvy   : Medium to Low
Goals        : Log a request or praise report quickly; track follow-ups; know their booth shift
Frustrations : Spreadsheets are hard on a phone; follow-ups get forgotten
Device       : Android or iOS phone
Context      : During the week, and at the prayer booth before and during the service
```

**Persona 3: Media Volunteer (Viewer)**

```
Name         : Church media team member
Age          : 20-45
Role         : Loads approved slides onto the videotron
Tech Savvy   : High
Goals        : Get the correct, final PNG or PDF for the service
Frustrations : Unclear final version; wrong file or wrong slide order
Device       : Laptop or desktop
Context      : Saturday afternoon, before the 17:00 service
```

### 3.2 Stakeholders

| Role | Name / Team | Interest |
| --- | --- | --- |
| Product Owner | Lead Intercessor | Decides features, priorities, and MVP scope |
| Tech Lead | \[Name\] | Architecture and tech stack decisions |
| Developer | \[Name\] | Implementation |
| Designer | \[Name\] | Slide templates and UI consistency |
| Church Leadership | \[Pastor / Elder\] | Approves consent policy and public display content |
| Media Team | \[Name\] | Videotron playback, file format, resolution |
| Intercessors (4) | Prayer team | Daily users; booth coverage |

### 3.3 RACI Matrix

| Activity | Product Owner | Tech Lead | Developer | Designer | Church Leadership | Media Team |
| --- | :-: | :-: | :-: | :-: | :-: | :-: |
| Define requirements | A | C | C | C | C | I |
| MVP scope and priorities | A | C | I | I | C | I |
| Architecture and tech stack | C | A | C | I | I | I |
| Backend implementation | I | C | A | I | I | I |
| Frontend (PWA) implementation | I | C | A | R | I | I |
| Slide template design | C | I | R | A | C | C |
| AI summary guidelines | A | C | R | I | C | I |
| Privacy and consent policy | C | C | I | I | A | I |
| Booth schedule rules | A | I | I | I | C | I |
| Testing and QA | I | A | R | C | I | I |
| Staging deployment | I | A | R | I | I | I |
| Production deployment | A | C | R | I | C | I |
| Demo to stakeholders | A | C | I | C | C | I |

---

## 4. Features & Requirements

### 4.1 Feature Priority (MoSCoW)

| Priority | Label | Meaning |
| --- | --- | --- |
| P0 | **Must Have** | Required for go-live |
| P1 | **Should Have** | Important, but go-live can proceed without it |
| P2 | **Could Have** | Post-launch backlog |
| P3 | **Won't Have** | Excluded for now |

### 4.2 Feature List

| ID | Feature | Priority | Target Sprint | Status | PIC | Notes |
| --- | --- | --- | --- | --- | --- | --- |
| F-01 | Authentication and Roles | P0 | Sprint 1 | Todo | Developer | Invite-only; roles: admin, intercessor, viewer |
| F-02 | Dashboard | P0 | Sprint 1 | Todo | Developer | Urgent count, slide deadline, next booth duty |
| F-03 | Prayer Request CRUD | P0 | Sprint 1 | Todo | Developer | Identity color #E5AD38; urgent flag |
| F-04 | Praise Report CRUD | P0 | Sprint 1 | Todo | Developer | Identity color #E5AD38; same structure as prayer |
| F-05 | Sort, Filter and Search | P0 | Sprint 2 | Todo | Developer | Date, category, gender, priority |
| F-06 | AI Summary by Category | P0 | Sprint 2 | Todo | Developer | Human approval required before use |
| F-07 | Slide Generation and Export | P0 | Sprint 3 | Todo | Developer | Prayer and praise templates; PNG and PDF |
| F-08 | Urgent Follow-Up Log | P0 | Sprint 2 | Todo | Developer | Approach status for urgent requests |
| F-09 | Prayer Booth Scheduling | P0 | Sprint 2 | Todo | Developer | 4 intercessors; shifts and swaps |
| F-10 | Responsive PWA | P0 | Sprint 1 | Todo | Developer | Installable to home screen |
| F-11 | Settings, Profile and Privacy Tools | P1 | Sprint 3 | Todo | Developer | Export or delete own data (UU PDP) |
| F-12 | CSV Export | P1 | Post-launch | Backlog | Developer | Backup of records |
| F-13 | Audit Log Viewer | P1 | Post-launch | Backlog | Developer | Admin only |
| F-14 | CSV Import | P2 | Post-launch | Backlog | Developer | Migrate old spreadsheet rows |
| F-15 | Public Member Submission Form (QR) | P2 | Post-launch | Backlog | - | Requires consent wording first |
| F-16 | WhatsApp and Push Reminders | P2 | Post-launch | Backlog | - | Booth and follow-up reminders |

### 4.3 Functional Requirements

#### F-01: Authentication and Roles

**Description:** Accounts are invite-only. The admin invites intercessors by email, and each user sets their own password. Roles: **admin** (full access, approves summaries and exports, manages roster), **intercessor** (create, edit, follow up, view roster), **viewer** (sees approved presentations and exports only).

**Requirements:**

- [ ] Admin invites a user by email; the invite link expires after 72 hours
- [ ] Passwords have at least 10 characters and are hashed with bcrypt (cost factor 12)
- [ ] Login returns an access token (1 hour) and a refresh token (7 days, rotated on every refresh)
- [ ] After 5 failed logins, the account is locked for 15 minutes
- [ ] Viewers cannot access prayer requests, follow-up notes, or AI drafts
- [ ] Logout revokes the refresh token on the server

**Acceptance Criteria:**

```gherkin
Scenario: Successful login
  GIVEN an active intercessor account exists
  WHEN the user submits the correct email and password
  THEN the user is taken to the dashboard
  AND the access and refresh tokens are stored securely

Scenario: Viewer requests a prayer request list
  GIVEN the user has the viewer role
  WHEN the user calls GET /api/v1/prayer-requests
  THEN the API responds 403 with error_code FORBIDDEN

Scenario: Account locked after repeated failures
  GIVEN the user has failed to log in 5 times
  WHEN the user tries again within 15 minutes
  THEN the API responds 423 with error_code ACCOUNT_LOCKED
```

---

#### F-02: Dashboard

**Description:** A mobile-first home screen that shows what needs attention now.

**Requirements:**

- [ ] Next service card: date, time (17:00 WIB), location (GBI Aruna)
- [ ] Slide deadline countdown for the next service (default Saturday 12:00 WIB, configurable)
- [ ] Count of urgent requests for the next service, highlighted in #FF5500
- [ ] List of urgent requests with no follow-up in the last 7 days, tap to open
- [ ] 'My next booth shift' card for the signed-in user
- [ ] Count of prayer requests and praise reports added this week
- [ ] First load under 3 seconds on 4G (p75)

**Acceptance Criteria:**

```gherkin
Scenario: Deadline warning
  GIVEN the slide deadline is less than 24 hours away
  AND the presentation for that service is not exported
  WHEN the dashboard loads
  THEN a warning banner shows 'Slides not exported yet'
```

---

#### F-03: Prayer Request CRUD

**Description:** Create, read, update, and soft-delete prayer requests. Each request belongs to a service and a category.

**Fields:** title, requester name (optional), requester gender (male, female, not specified), category (configurable list such as Health, Family, Finance, Work, Spiritual, Relationship, Other), is\_urgent, content, received date, service, display consent (yes, anonymous, no; default no), status (open, in prayer, answered, closed).

**Requirements:**

- [ ] Create, read, update, and soft-delete (deleted\_at) for prayer requests
- [ ] Urgent requests show a badge in #FF5500 and sort to the top by default
- [ ] Display consent defaults to 'no'; a request is eligible for slides only when consent is 'yes' or 'anonymous'
- [ ] Duplicate warning when the same requester name and a similar title appear within 7 days
- [ ] Every create, update, and delete is written to the audit log (without request content)
- [ ] Primary actions sit within thumb reach at the bottom of the mobile screen

**Acceptance Criteria:**

```gherkin
Scenario: Create an urgent prayer request
  GIVEN an intercessor is on the New Prayer Request form
  WHEN they fill in title, category and content, mark it urgent, and tap Save
  THEN the request is saved and the API responds 201
  AND the request appears at the top of the list with an urgent badge

Scenario: Request without display consent cannot go on a slide
  GIVEN a prayer request has display_consent = no
  WHEN an intercessor adds it to a presentation
  THEN the app blocks the action with the message 'This request has no display consent'

Scenario: Duplicate warning
  GIVEN a request from the same requester was saved 3 days ago
  WHEN a new request with a similar title is saved
  THEN the app shows a warning and asks the user to confirm
```

---

#### F-04: Praise Report CRUD

**Description:** Same behavior as prayer requests, for testimonies of God's work. Both prayer and praise use the identity color #E5AD38, so labels and icons must distinguish them clearly.

**Fields:** title, reporter name (optional), reporter gender, category (Healing, Provision, Breakthrough, Salvation, Family, Other), testimony content, reported date, service, display consent (default no), optional link to a source follow-up.

**Requirements:**

- [ ] Create, read, update, and soft-delete for praise reports
- [ ] Display consent rules are identical to F-03
- [ ] A praise report can link to the follow-up it came from (F-08)
- [ ] Praise reports have no urgency flag; they can be marked 'featured' instead

**Acceptance Criteria:**

```gherkin
Scenario: Create praise report from a follow-up
  GIVEN a follow-up has condition answered
  WHEN the intercessor taps Create praise report draft
  THEN the praise form opens pre-filled with title and category
  AND display consent is set to no until the intercessor confirms
```

---

#### F-05: Sort, Filter and Search

**Description:** Find and order records by date, category, gender, and urgency.

**Requirements:**

- [ ] Sort by received date (newest first by default), category, gender, and priority (urgent first)
- [ ] Filter chips for service, category, gender, urgent, status, and display consent
- [ ] Full-text search over title, requester name, and content
- [ ] Results return in under 500 ms (p95) for up to 5,000 records
- [ ] Filters are kept in the URL query string so the same view can be shared among intercessors
- [ ] Table view with column toggles on desktop; card view on mobile

**Acceptance Criteria:**

```gherkin
Scenario: Filter urgent health requests
  GIVEN 40 prayer requests exist for the service
  WHEN the user selects category Health and the urgent filter
  THEN only matching requests are listed
  AND the result count matches the list
```

---

#### F-06: AI Summary by Category

**Description:** The AI groups eligible records by category and drafts a short summary for each group, in English or Bahasa Indonesia. The output is a draft that a human must approve before it can be used on a slide.

**Requirements:**

- [ ] Input is the set of records selected for one service and one kind (prayer or praise)
- [ ] Only records with display consent 'yes' or 'anonymous' are included in slide summaries
- [ ] Output is one summary per category with a list of source record IDs
- [ ] Only minimal fields go to the AI provider: category, title, content, and a name only when consent is 'yes'; with 'anonymous' the name is replaced with 'Person A'
- [ ] Phone numbers, addresses, and other contact details are stripped before sending
- [ ] Output is stored as a draft labelled AI-generated until a human approves it
- [ ] Human edits are tracked; the original AI text is kept for audit
- [ ] Timeout at 15 seconds; on failure the user can retry or write the summary manually, and no partial draft is saved
- [ ] Each summary stores the prompt version and model name; logs record token counts and latency, never content

**Acceptance Criteria:**

```gherkin
Scenario: Generate category summaries
  GIVEN 12 eligible prayer requests exist for the next service
  WHEN the admin taps Summarize by category
  THEN a draft summary appears for each category that has at least one request
  AND each draft lists its source request IDs

Scenario: Provider times out
  GIVEN the AI provider does not respond within 15 seconds
  WHEN the request ends
  THEN the app shows 'Summary failed. Retry or write it manually.'
  AND no partial draft is saved

Scenario: Unapproved summary blocks export
  GIVEN a summary is still a draft
  WHEN the admin tries to export the presentation
  THEN the export is blocked with a message to approve the summary first
```

---

#### F-07: Slide Generation and Export

**Description:** Builds a presentation set for a service from approved summaries or eligible individual records, using one of two templates: **Prayer** and **Praise**. Each template has its own layout. Exports are PNG (one file per slide, zipped) or PDF (one file, all slides).

**Requirements:**

- [ ] Two HTML/CSS templates at 1920 x 1080 (16:9): prayer and praise
- [ ] Auto-pagination: up to 4 items per slide for prayer and 3 for praise (configurable)
- [ ] Body text is at least 36 px on the 1920 x 1080 canvas so it reads on the videotron
- [ ] Preview and export use the same template source, so output matches what the admin sees
- [ ] Admin can reorder and remove slides, and edit text overrides without changing the source records
- [ ] Rendering runs on the server in headless Chromium; export runs as a background job with status polling
- [ ] Export completes within 10 seconds (p95) for 20 slides
- [ ] Each export is stored with a version number, time, and creator; earlier exports stay downloadable
- [ ] Export is blocked if any slide has an item without display consent, or an unapproved summary
- [ ] Exported files contain no requester names beyond what the slide displays and no file metadata that exposes records
- [ ] Viewers can download the latest approved export

**Acceptance Criteria:**

```gherkin
Scenario: Export prayer slides as PDF
  GIVEN 9 eligible prayer requests are added to a presentation
  WHEN the admin taps Export as PDF
  THEN a 3-page PDF is generated within 10 seconds
  AND the export is saved as version 1 with its creation time

Scenario: Export blocked by consent
  GIVEN a slide contains an item with display_consent = no
  WHEN the admin taps Export
  THEN the export is blocked and the item is highlighted
```

---

#### F-08: Urgent Follow-Up Log (Approach Status)

**Description:** Intercessors record each contact with the person behind an urgent request: visit, call, or message, and the person's current condition. This is internal only and never appears on slides or in AI prompts.

**Fields:** prayer request, contact date, channel (visit, phone, WhatsApp, other), update type (documentation, life update, current condition, other), condition status (improving, stable, worsening, answered, unreachable), notes, next action, next action date.

**Requirements:**

- [ ] A follow-up can be logged from the request detail screen in under 60 seconds (usability test)
- [ ] Multiple follow-ups per request, shown as a timeline with newest first
- [ ] Only intercessors and admins can read follow-up notes
- [ ] Status 'answered' offers a one-tap 'Create praise report draft' action (F-04)
- [ ] Follow-up content is excluded from AI prompts and slides
- [ ] Urgent requests with no follow-up in 7 days appear on the dashboard (F-02)

**Acceptance Criteria:**

```gherkin
Scenario: Log a follow-up visit
  GIVEN an urgent prayer request exists
  WHEN the intercessor logs a visit with condition improving and a next action date
  THEN the entry appears at the top of the timeline
  AND the request is removed from the dashboard reminder list
```

---

#### F-09: Prayer Booth Scheduling

**Description:** The admin defines shifts for each service at the prayer booth. Each shift has a capacity (default 2). The four intercessors are assigned to shifts. Intercessors can request swaps, and the admin approves or declines.

**Requirements:**

- [ ] Admin creates shifts per service (label, start time, end time, capacity 1 to 4)
- [ ] Admin assigns intercessors; the app warns on overbooking and on shifts with no one assigned
- [ ] Roster is visible to all intercessors: cards on mobile, a table on desktop
- [ ] A rotation helper suggests the intercessor with the fewest shifts in the last 4 weeks (suggestion only)
- [ ] Swap request: an intercessor asks a colleague to swap; the admin approves or declines; both are notified in the app
- [ ] Admin can publish the roster; changes after publishing are logged
- [ ] Each intercessor sees their own upcoming shifts on the dashboard

**Acceptance Criteria:**

```gherkin
Scenario: Schedule four intercessors across two shifts
  GIVEN two shifts with capacity 2 exist for the Saturday service
  WHEN the admin assigns all four intercessors
  THEN no shift is overbooked
  AND the roster shows 4 of 4 intercessors assigned

Scenario: Approved swap
  GIVEN intercessor A is assigned to Shift 1
  WHEN A requests a swap with B for Shift 1 and the admin approves
  THEN the assignments are updated
  AND both intercessors see the change on their dashboards
```

---

#### F-10: Responsive PWA

**Description:** The web app behaves like a mobile app when installed from the browser, in the same way as the church's devotional app.

**Requirements:**

- [ ] Web app manifest with name, short name, theme color, and icons (192 px and 512 px)
- [ ] Service worker caches the app shell so the app opens quickly on weak connections
- [ ] Install prompt shown on supported mobile browsers, with iOS 'Add to Home Screen' instructions
- [ ] Tap targets are at least 44 px; text remains readable from 360 px width up
- [ ] Pages load with status bar and safe-area spacing on phones

**Acceptance Criteria:**

```gherkin
Scenario: Install to home screen
  GIVEN the user opens the app on Android Chrome
  WHEN the user accepts the install prompt
  THEN the app opens in standalone mode from the home screen icon
```

---

### 4.4 Non-Functional Requirements

| Category | Requirement | Target | Priority |
| --- | --- | --- | --- |
| **Performance** | API response time (p95) | Under 500 ms | P0 |
| **Performance** | Slide export time (p95, 20 slides) | Under 10 s | P0 |
| **Performance** | First load on 4G (p75) | Under 3 s | P0 |
| **Availability** | Overall uptime | 99.5% or more | P0 |
| **Availability** | Uptime during Saturday window (16:00 to 19:00 WIB) | 99.9% or more | P0 |
| **Security** | Password hashing | bcrypt, cost factor 12 | P0 |
| **Security** | JWT access token expiry | 1 hour | P0 |
| **Security** | JWT refresh token expiry | 7 days, rotated on use | P0 |
| **Security** | HTTPS only | Required in staging and production | P0 |
| **Security** | Rate limiting | 100 requests per minute per IP | P0 |
| **Security** | Role-based access control | Enforced on every endpoint | P0 |
| **Security** | Secrets | Loaded from environment only, never committed | P0 |
| **Privacy** | Display consent default | 'no' | P0 |
| **Privacy** | PII in logs | Not allowed | P0 |
| **Privacy** | Data hosting | Region to be confirmed (Q-11) | P1 |
| **Compatibility** | Android | Chrome, latest two major versions | P0 |
| **Compatibility** | iOS | Safari 16.4 or newer (home screen web app support) | P0 |
| **Compatibility** | Desktop | Latest Chrome, Edge, and Firefox | P0 |
| **Accessibility** | Text contrast | WCAG 2.1 AA; black text on #FF5500 and #E5AD38 | P1 |
| **Scalability** | Concurrent users | 50 without degradation | P1 |
| **Offline** | Read-only cache of roster and latest export | Yes | P1 |
| **Offline** | Offline writes | No (post-launch) | P2 |

---

## 5. User Stories

### Epic 1: Access and Dashboard

| ID | User Story | Priority | Story Points |
| --- | --- | --- | --- |
| US-01 | As an **admin**, I want to **invite intercessors by email** so that **only our team can access the data** | P0 | 3 |
| US-02 | As an **intercessor**, I want to **set my password from the invite link** so that **I can start using the app** | P0 | 2 |
| US-03 | As an **intercessor**, I want to **see the next service, slide deadline, and urgent count** so that **I know what needs attention** | P0 | 3 |
| US-04 | As an **intercessor**, I want to **install the app to my home screen** so that **it opens like a mobile app** | P0 | 2 |
| US-05 | As an **intercessor**, I want to **export my own data** so that **I can exercise my access right under UU PDP** | P1 | 2 |

### Epic 2: Prayer Requests and Praise Reports

| ID | User Story | Priority | Story Points |
| --- | --- | --- | --- |
| US-06 | As an **intercessor**, I want to **add a prayer request with category and urgency** so that **the team sees it at the right priority** | P0 | 3 |
| US-07 | As an **intercessor**, I want to **edit or delete a request I entered** so that **I can correct mistakes** | P0 | 2 |
| US-08 | As an **intercessor**, I want to **add a praise report** so that **testimonies are recorded for the service** | P0 | 2 |
| US-09 | As an **intercessor**, I want to **sort and filter records by date, category, gender, and urgency** so that **I can find what I need quickly** | P0 | 5 |
| US-10 | As an **intercessor**, I want to **search by name or keyword** so that **I can find one specific request** | P0 | 2 |

### Epic 3: AI Summaries and Slides

| ID | User Story | Priority | Story Points |
| --- | --- | --- | --- |
| US-11 | As the **admin**, I want the **AI to group requests by category and draft summaries** so that **I save time every week** | P0 | 5 |
| US-12 | As the **admin**, I want to **review and edit every AI draft before use** so that **no inaccurate text reaches the screen** | P0 | 3 |
| US-13 | As the **admin**, I want to **build a presentation from approved summaries and eligible records** so that **the slides are ready for the videotron** | P0 | 5 |
| US-14 | As the **admin**, I want to **export the set as PNG or PDF** so that **the media team can load it** | P0 | 3 |
| US-15 | As a **media volunteer**, I want to **download only the latest approved export** so that **I never use an outdated file** | P0 | 1 |

### Epic 4: Urgent Follow-Up

| ID | User Story | Priority | Story Points |
| --- | --- | --- | --- |
| US-16 | As an **intercessor**, I want to **log each contact with a person who has an urgent need**, including condition and dates, so that **the team knows the latest status** | P0 | 3 |
| US-17 | As an **intercessor**, I want to **turn an answered prayer into a praise report draft** so that **testimonies are not lost** | P0 | 2 |
| US-18 | As the **admin**, I want to **see urgent requests with no follow-up in 7 days** so that **nothing is missed** | P0 | 2 |

### Epic 5: Prayer Booth Scheduling

| ID | User Story | Priority | Story Points |
| --- | --- | --- | --- |
| US-19 | As the **admin**, I want to **create shifts and assign the 4 intercessors** so that **the booth is covered every Saturday** | P0 | 3 |
| US-20 | As an **intercessor**, I want to **request a swap and see the approved change** so that **I can handle a schedule clash** | P0 | 3 |
| US-21 | As an **intercessor**, I want to **see my upcoming shifts on the dashboard** so that **I do not miss my duty** | P0 | 1 |

---

## 6. Technical Architecture

> **Note for AI:** This section is the main reference for all technical decisions. Stay consistent with the tech stack, naming conventions, architecture pattern, folder structure, and API response format defined here.

### 6.1 Tech Stack

| Layer | Technology | Version | Notes |
| --- | --- | --- | --- |
| **Frontend** | Vue 3 with Quasar Framework (PWA mode) | Quasar 2.x, Vue 3.x | Responsive UI, Material components, installable |
| **Frontend language** | TypeScript | 5.x | Typed API models |
| **Client state** | Pinia | Latest stable at Sprint 0 | Session, filters, drafts |
| **Backend** | Go with Gin | Latest stable Go and Gin at Sprint 0 | REST API under /api/v1 |
| **Database access** | pgx with sqlc | Latest stable at Sprint 0 | Type-safe SQL, no hidden ORM behavior |
| **Migrations** | golang-migrate | Latest stable at Sprint 0 | Up and down migrations |
| **Database** | PostgreSQL | 16 or newer | Primary store, UUID v4 keys |
| **Rate limiting** | In-memory limiter (MVP), Redis if scaled | - | Keeps MVP infrastructure small |
| **Auth** | JWT (golang-jwt) and bcrypt | Latest stable at Sprint 0 | Access and refresh tokens |
| **File storage** | S3-compatible object storage (Cloudflare R2 or MinIO) | - | Exports and template assets, presigned URLs |
| **Rendering** | chromedp with headless Chromium | Latest stable at Sprint 0 | Server-side PNG and PDF export |
| **AI** | LLM API behind a provider interface (OpenAI, Google Gemini, or Anthropic Claude) | Model to be selected (Q-02) | Summaries only, human approval required |
| **Logging** | log/slog, JSON output | Go standard library | Structured logs, no PII |
| **Error tracking** | Sentry (Go SDK and Vue SDK) | Latest stable at Sprint 0 | Errors from both layers |
| **Hosting** | Single VPS with Docker Compose and Caddy | - | HTTPS via Caddy; staging and production |
| **CI/CD** | GitHub Actions | - | Lint, test, build, deploy |

> **Why a modular monolith:** One Go binary with one package per domain keeps deployment and operations simple for a team of 2 to 3 people. The domains can be split into services later if the church grows, but that is not needed for v1.0.

### 6.2 System Architecture

```
+-----------------------------------------------------------------+
|                          CLIENT LAYER                            |
|   Quasar PWA (Vue 3 + TypeScript)                                |
|   Android Chrome | iOS Safari | Desktop browsers                |
+-------------------------------+---------------------------------+
                                | HTTPS, JSON, JWT
+-------------------------------v---------------------------------+
|                     CADDY (TLS, reverse proxy)                   |
+-------------------------------+---------------------------------+
+-------------------------------v---------------------------------+
|                   GO API (Gin), base path /api/v1                |
|   auth | dashboard | prayer | praise | followup | booth        |
|   ai | presentation | audit | users        (modular monolith)  |
|   Middleware: JWT, RBAC, rate limit, request ID, logging, recover|
+------+------------------+------------------+--------------+-----+
       |                  |                  |              |
+------v------+   +-------v-------+   +------v-------+  +---v--------+
| PostgreSQL  |   | Object store  |   | Renderer     |  | AI provider|
| (all data)  |   | (exports,     |   | (headless    |  | (LLM API   |
|             |   |  templates)   |   |  Chromium)   |  |  via iface)|
+-------------+   +---------------+   +--------------+  +------------+
```

**Key flows:** The summary flow runs from the admin's browser to the API, which filters eligible records, strips contact details, calls the AI provider, and stores a draft. The export flow creates a job, renders each slide with headless Chromium from the same template source as the preview, stores the file in object storage, and returns a signed download link.

### 6.3 Database Schema

#### Design Decisions

- **Soft delete:** Business tables use `deleted_at`. The application never runs hard deletes on them.
- **Audit fields:** Every table has `created_at`, `updated_at`, `created_by`, and `updated_by`.
- **UUID v4:** All primary keys use `gen_random_uuid()`, matching the route format `/prayer-requests/{uuid}`.
- **Naming:** snake\_case for tables and columns.
- **Time zones:** Timestamps use `TIMESTAMPTZ`, stored in UTC and displayed in Asia/Jakarta (WIB).
- **Categories as data:** Categories live in a lookup table, so the church can add or rename one without a migration.
- **Enumerations:** Fixed value sets use `CHECK` constraints.
- **Sensitive columns:** `requester_name`, `content`, and `notes` hold personal or health-related data and are excluded from logs, AI prompts (unless eligible), and exports.
- **Slide order:** Stored as ordered JSONB on `presentations`, so the builder can reorder without many row updates.

#### DDL Schema

```sql
-- ================================================================
-- TABLE: users
-- ================================================================
CREATE TABLE users (
    id             UUID         PRIMARY KEY DEFAULT gen_random_uuid(),
    full_name      VARCHAR(100) NOT NULL,
    email          VARCHAR(255) NOT NULL,
    password_hash  VARCHAR(255) NULL,                 -- NULL until invite is accepted
    role           VARCHAR(20)  NOT NULL DEFAULT 'intercessor'
                   CHECK (role IN ('admin', 'intercessor', 'viewer')),
    is_active      BOOLEAN      NOT NULL DEFAULT true,
    failed_logins  SMALLINT     NOT NULL DEFAULT 0,
    locked_until   TIMESTAMPTZ  NULL,
    last_login_at  TIMESTAMPTZ  NULL,
    deleted_at     TIMESTAMPTZ  NULL,
    created_at     TIMESTAMPTZ  NOT NULL DEFAULT now(),
    updated_at     TIMESTAMPTZ  NOT NULL DEFAULT now(),
    created_by     UUID         NULL REFERENCES users(id),
    updated_by     UUID         NULL REFERENCES users(id),
    CONSTRAINT uq_users_email UNIQUE (email)
);

-- ================================================================
-- TABLE: user_invites
-- ================================================================
CREATE TABLE user_invites (
    id           UUID         PRIMARY KEY DEFAULT gen_random_uuid(),
    email        VARCHAR(255) NOT NULL,
    role         VARCHAR(20)  NOT NULL CHECK (role IN ('admin', 'intercessor', 'viewer')),
    token_hash   VARCHAR(255) NOT NULL UNIQUE,        -- SHA-256 of invite token
    expires_at   TIMESTAMPTZ  NOT NULL,              -- created_at + 72 hours
    accepted_at  TIMESTAMPTZ  NULL,
    created_at   TIMESTAMPTZ  NOT NULL DEFAULT now(),
    created_by   UUID         NULL REFERENCES users(id)
);

-- ================================================================
-- TABLE: refresh_tokens (rotation on every refresh)
-- ================================================================
CREATE TABLE refresh_tokens (
    id          UUID         PRIMARY KEY DEFAULT gen_random_uuid(),
    user_id     UUID         NOT NULL REFERENCES users(id) ON DELETE CASCADE,
    token_hash  VARCHAR(255) NOT NULL UNIQUE,         -- SHA-256 of token
    expires_at  TIMESTAMPTZ  NOT NULL,
    revoked_at  TIMESTAMPTZ  NULL,                    -- NULL = still valid
    created_at  TIMESTAMPTZ  NOT NULL DEFAULT now()
);

-- ================================================================
-- TABLE: categories (lookup, configurable)
-- ================================================================
CREATE TABLE categories (
    id          UUID        PRIMARY KEY DEFAULT gen_random_uuid(),
    kind        VARCHAR(10) NOT NULL CHECK (kind IN ('prayer', 'praise')),
    name        VARCHAR(60) NOT NULL,
    sort_order  INT         NOT NULL DEFAULT 0,
    deleted_at  TIMESTAMPTZ NULL,
    created_at  TIMESTAMPTZ NOT NULL DEFAULT now(),
    updated_at  TIMESTAMPTZ NOT NULL DEFAULT now(),
    CONSTRAINT uq_categories_kind_name UNIQUE (kind, name)
);

-- ================================================================
-- TABLE: services (Saturday 17:00, GBI Aruna)
-- ================================================================
CREATE TABLE services (
    id              UUID         PRIMARY KEY DEFAULT gen_random_uuid(),
    starts_at       TIMESTAMPTZ  NOT NULL,
    location        VARCHAR(150) NOT NULL DEFAULT 'GBI Aruna, Bandung',
    slide_deadline  TIMESTAMPTZ  NULL,               -- default: Sat 12:00 WIB
    notes           TEXT         NULL,
    deleted_at      TIMESTAMPTZ  NULL,
    created_at      TIMESTAMPTZ  NOT NULL DEFAULT now(),
    updated_at      TIMESTAMPTZ  NOT NULL DEFAULT now(),
    created_by      UUID         NULL REFERENCES users(id),
    updated_by      UUID         NULL REFERENCES users(id),
    CONSTRAINT uq_services_starts_at UNIQUE (starts_at)
);

-- ================================================================
-- TABLE: prayer_requests
-- ================================================================
CREATE TABLE prayer_requests (
    id                UUID         PRIMARY KEY DEFAULT gen_random_uuid(),
    service_id        UUID         NULL REFERENCES services(id) ON DELETE RESTRICT,
    category_id       UUID         NOT NULL REFERENCES categories(id) ON DELETE RESTRICT,
    requester_name    VARCHAR(100) NULL,               -- sensitive
    requester_gender  VARCHAR(20)  NOT NULL DEFAULT 'unspecified'
                      CHECK (requester_gender IN ('male', 'female', 'unspecified')),
    title             VARCHAR(255) NOT NULL,
    content           TEXT         NOT NULL,           -- sensitive
    is_urgent         BOOLEAN      NOT NULL DEFAULT false,
    status            VARCHAR(20)  NOT NULL DEFAULT 'open'
                      CHECK (status IN ('open', 'in_prayer', 'answered', 'closed')),
    display_consent   VARCHAR(20)  NOT NULL DEFAULT 'no'
                      CHECK (display_consent IN ('yes', 'anonymous', 'no')),
    received_at       TIMESTAMPTZ  NOT NULL DEFAULT now(),
    deleted_at        TIMESTAMPTZ  NULL,
    created_at        TIMESTAMPTZ  NOT NULL DEFAULT now(),
    updated_at        TIMESTAMPTZ  NOT NULL DEFAULT now(),
    created_by        UUID         NULL REFERENCES users(id),
    updated_by        UUID         NULL REFERENCES users(id)
);

-- ================================================================
-- TABLE: follow_ups (urgent approach status, internal only)
-- ================================================================
CREATE TABLE follow_ups (
    id                 UUID         PRIMARY KEY DEFAULT gen_random_uuid(),
    prayer_request_id  UUID         NOT NULL REFERENCES prayer_requests(id) ON DELETE RESTRICT,
    contact_date       DATE         NOT NULL,
    channel            VARCHAR(20)  NOT NULL
                       CHECK (channel IN ('visit', 'phone', 'whatsapp', 'other')),
    update_type        VARCHAR(30)  NOT NULL
                       CHECK (update_type IN ('documentation', 'life_update', 'current_condition', 'other')),
    condition_status   VARCHAR(20)  NOT NULL
                       CHECK (condition_status IN ('improving', 'stable', 'worsening', 'answered', 'unreachable')),
    notes              TEXT         NOT NULL,           -- sensitive, never on slides or in AI prompts
    next_action        VARCHAR(255) NULL,
    next_action_date   DATE         NULL,
    deleted_at         TIMESTAMPTZ  NULL,
    created_at         TIMESTAMPTZ  NOT NULL DEFAULT now(),
    updated_at         TIMESTAMPTZ  NOT NULL DEFAULT now(),
    created_by         UUID         NULL REFERENCES users(id),
    updated_by         UUID         NULL REFERENCES users(id)
);

-- ================================================================
-- TABLE: praise_reports
-- ================================================================
CREATE TABLE praise_reports (
    id                  UUID         PRIMARY KEY DEFAULT gen_random_uuid(),
    service_id          UUID         NULL REFERENCES services(id) ON DELETE RESTRICT,
    category_id         UUID         NOT NULL REFERENCES categories(id) ON DELETE RESTRICT,
    source_follow_up_id UUID         NULL REFERENCES follow_ups(id) ON DELETE SET NULL,
    reporter_name       VARCHAR(100) NULL,               -- sensitive
    reporter_gender     VARCHAR(20)  NOT NULL DEFAULT 'unspecified'
                        CHECK (reporter_gender IN ('male', 'female', 'unspecified')),
    title               VARCHAR(255) NOT NULL,
    content             TEXT         NOT NULL,           -- sensitive
    is_featured         BOOLEAN      NOT NULL DEFAULT false,
    display_consent     VARCHAR(20)  NOT NULL DEFAULT 'no'
                        CHECK (display_consent IN ('yes', 'anonymous', 'no')),
    reported_at         TIMESTAMPTZ  NOT NULL DEFAULT now(),
    deleted_at          TIMESTAMPTZ  NULL,
    created_at          TIMESTAMPTZ  NOT NULL DEFAULT now(),
    updated_at          TIMESTAMPTZ  NOT NULL DEFAULT now(),
    created_by          UUID         NULL REFERENCES users(id),
    updated_by          UUID         NULL REFERENCES users(id)
);

-- ================================================================
-- TABLE: ai_summaries (draft until a human approves)
-- ================================================================
CREATE TABLE ai_summaries (
    id              UUID         PRIMARY KEY DEFAULT gen_random_uuid(),
    service_id      UUID         NOT NULL REFERENCES services(id) ON DELETE RESTRICT,
    category_id     UUID         NOT NULL REFERENCES categories(id) ON DELETE RESTRICT,
    kind            VARCHAR(10)  NOT NULL CHECK (kind IN ('prayer', 'praise')),
    source_ids      UUID[]       NOT NULL,              -- records used
    ai_text         TEXT         NOT NULL,              -- original model output, never edited
    final_text      TEXT         NULL,                  -- human-approved text
    status          VARCHAR(20)  NOT NULL DEFAULT 'draft'
                    CHECK (status IN ('draft', 'approved', 'rejected')),
    model_name      VARCHAR(100) NOT NULL,
    prompt_version  VARCHAR(20)  NOT NULL,
    approved_by     UUID         NULL REFERENCES users(id),
    approved_at     TIMESTAMPTZ  NULL,
    deleted_at      TIMESTAMPTZ  NULL,
    created_at      TIMESTAMPTZ  NOT NULL DEFAULT now(),
    updated_at      TIMESTAMPTZ  NOT NULL DEFAULT now(),
    created_by      UUID         NULL REFERENCES users(id),
    updated_by      UUID         NULL REFERENCES users(id)
);

-- ================================================================
-- TABLE: presentations (slide sets; versioned per service and kind)
-- ================================================================
CREATE TABLE presentations (
    id          UUID        PRIMARY KEY DEFAULT gen_random_uuid(),
    service_id  UUID        NOT NULL REFERENCES services(id) ON DELETE RESTRICT,
    kind        VARCHAR(10) NOT NULL CHECK (kind IN ('prayer', 'praise')),
    version     INT         NOT NULL DEFAULT 1,
    status      VARCHAR(20) NOT NULL DEFAULT 'draft'
                CHECK (status IN ('draft', 'ready', 'exported')),
    slides      JSONB       NOT NULL DEFAULT '[]'::jsonb,  -- ordered slides, item refs, text overrides
    deleted_at  TIMESTAMPTZ NULL,
    created_at  TIMESTAMPTZ NOT NULL DEFAULT now(),
    updated_at  TIMESTAMPTZ NOT NULL DEFAULT now(),
    created_by  UUID        NULL REFERENCES users(id),
    updated_by  UUID        NULL REFERENCES users(id),
    CONSTRAINT uq_presentation_version UNIQUE (service_id, kind, version)
);

-- ================================================================
-- TABLE: presentation_exports (export jobs and files)
-- ================================================================
CREATE TABLE presentation_exports (
    id               UUID        PRIMARY KEY DEFAULT gen_random_uuid(),
    presentation_id  UUID        NOT NULL REFERENCES presentations(id) ON DELETE RESTRICT,
    format           VARCHAR(5)  NOT NULL CHECK (format IN ('png', 'pdf')),
    status           VARCHAR(20) NOT NULL DEFAULT 'queued'
                     CHECK (status IN ('queued', 'running', 'done', 'failed')),
    storage_key      TEXT        NULL,
    error_message    TEXT        NULL,                  -- technical message only, no PII
    created_at       TIMESTAMPTZ NOT NULL DEFAULT now(),
    created_by       UUID        NULL REFERENCES users(id)
);

-- ================================================================
-- TABLE: booth_shifts and booth_assignments (prayer booth roster)
-- ================================================================
CREATE TABLE booth_shifts (
    id           UUID         PRIMARY KEY DEFAULT gen_random_uuid(),
    service_id   UUID         NOT NULL REFERENCES services(id) ON DELETE RESTRICT,
    label        VARCHAR(50)  NOT NULL,
    starts_at    TIMESTAMPTZ  NOT NULL,
    ends_at      TIMESTAMPTZ  NOT NULL,
    capacity     SMALLINT     NOT NULL DEFAULT 2 CHECK (capacity BETWEEN 1 AND 4),
    is_published BOOLEAN      NOT NULL DEFAULT false,
    deleted_at   TIMESTAMPTZ  NULL,
    created_at   TIMESTAMPTZ  NOT NULL DEFAULT now(),
    updated_at   TIMESTAMPTZ  NOT NULL DEFAULT now(),
    created_by   UUID         NULL REFERENCES users(id),
    updated_by   UUID         NULL REFERENCES users(id),
    CONSTRAINT chk_booth_shift_time CHECK (ends_at > starts_at)
);

CREATE TABLE booth_assignments (
    id                 UUID        PRIMARY KEY DEFAULT gen_random_uuid(),
    shift_id           UUID        NOT NULL REFERENCES booth_shifts(id) ON DELETE RESTRICT,
    user_id            UUID        NOT NULL REFERENCES users(id) ON DELETE RESTRICT,
    status             VARCHAR(20) NOT NULL DEFAULT 'assigned'
                       CHECK (status IN ('assigned', 'swap_requested', 'cancelled')),
    swap_with_user_id  UUID        NULL REFERENCES users(id),
    deleted_at         TIMESTAMPTZ NULL,
    created_at         TIMESTAMPTZ NOT NULL DEFAULT now(),
    updated_at         TIMESTAMPTZ NOT NULL DEFAULT now(),
    created_by         UUID        NULL REFERENCES users(id),
    updated_by         UUID        NULL REFERENCES users(id)
);

-- Partial unique index so a soft-deleted assignment does not block re-assigning
CREATE UNIQUE INDEX uq_booth_assignment_active
    ON booth_assignments(shift_id, user_id) WHERE deleted_at IS NULL;

-- ================================================================
-- TABLE: audit_logs (field names only, never content)
-- ================================================================
CREATE TABLE audit_logs (
    id          UUID        PRIMARY KEY DEFAULT gen_random_uuid(),
    actor_id    UUID        NULL REFERENCES users(id) ON DELETE SET NULL,
    action      VARCHAR(50) NOT NULL,                  -- e.g. prayer_request.create
    entity      VARCHAR(50) NOT NULL,
    entity_id   UUID        NULL,
    metadata    JSONB       NULL,                      -- changed field names only
    ip_address  INET        NULL,
    created_at  TIMESTAMPTZ NOT NULL DEFAULT now()
);

-- ================================================================
-- INDEXES
-- ================================================================
CREATE INDEX idx_prayer_requests_service  ON prayer_requests(service_id) WHERE deleted_at IS NULL;
CREATE INDEX idx_prayer_requests_category ON prayer_requests(category_id) WHERE deleted_at IS NULL;
CREATE INDEX idx_prayer_requests_urgent   ON prayer_requests(is_urgent, received_at DESC) WHERE deleted_at IS NULL;
CREATE INDEX idx_praise_reports_service   ON praise_reports(service_id) WHERE deleted_at IS NULL;
CREATE INDEX idx_follow_ups_request       ON follow_ups(prayer_request_id, contact_date DESC);
CREATE INDEX idx_booth_assignments_user   ON booth_assignments(user_id);
CREATE INDEX idx_audit_logs_entity        ON audit_logs(entity, entity_id);
```

#### Table Relationships

| Parent | Relation | Child | Type | On Delete |
| --- | --- | --- | --- | --- |
| `users` | has many | `refresh_tokens` | 1:N | CASCADE |
| `services` | has many | `prayer_requests` | 1:N | RESTRICT |
| `services` | has many | `praise_reports` | 1:N | RESTRICT |
| `services` | has many | `booth_shifts` | 1:N | RESTRICT |
| `services` | has many | `presentations` | 1:N | RESTRICT |
| `categories` | has many | `prayer_requests` / `praise_reports` | 1:N | RESTRICT |
| `prayer_requests` | has many | `follow_ups` | 1:N | RESTRICT |
| `follow_ups` | may create | `praise_reports` | 1:N | SET NULL |
| `booth_shifts` | has many | `booth_assignments` | 1:N | RESTRICT |
| `presentations` | has many | `presentation_exports` | 1:N | RESTRICT |

#### ERD (Mermaid)

```mermaid
erDiagram
    users ||--o{ refresh_tokens : has
    users ||--o{ booth_assignments : takes
    users ||--o{ follow_ups : logs
    services ||--o{ prayer_requests : receives
    services ||--o{ praise_reports : receives
    services ||--o{ booth_shifts : has
    services ||--o{ presentations : has
    services ||--o{ ai_summaries : has
    categories ||--o{ prayer_requests : classifies
    categories ||--o{ praise_reports : classifies
    prayer_requests ||--o{ follow_ups : has
    follow_ups ||--o{ praise_reports : may-create
    booth_shifts ||--o{ booth_assignments : has
    presentations ||--o{ presentation_exports : produces
```

#### Migration Management (golang-migrate)

```bash
# Apply all pending migrations
migrate -path db/migrations -database "$DATABASE_URL" up

# Roll back one migration
migrate -path db/migrations -database "$DATABASE_URL" down 1

# Show current version
migrate -path db/migrations -database "$DATABASE_URL" version
```

**Migration rules:**

1. Never edit a migration file that has already run in production.
2. One migration per pull request, so each one is easy to review and roll back.
3. Test the `down` migration in staging before merging to `main`.
4. New columns on populated tables are added as NULL first, backfilled, then set to NOT NULL in a separate step.
5. Never DROP a column or table directly. Deprecate it for at least one release first.

---

### 6.4 API Contract

**Base URL:** `https://api.legacy-intercessor.example/api/v1` (replace with the real domain at Sprint 0)

#### Standard Response Format

```json
// Success: single resource
{
  "status": "success",
  "message": "Prayer request created",
  "data": { }
}

// Success: paginated list
{
  "status": "success",
  "message": "Data retrieved successfully",
  "data": [ ],
  "meta": { "page": 1, "limit": 20, "total": 45, "total_pages": 3, "has_next": true, "has_prev": false }
}

// Error
{
  "status": "error",
  "message": "Human-readable error message",
  "error_code": "VALIDATION_ERROR",
  "errors": { "title": ["Title is required"] }
}
```

#### Rate Limit Response Headers

Every response includes these headers:

```
X-RateLimit-Limit: 100          // requests allowed per window
X-RateLimit-Remaining: 87       // requests left in this window
X-RateLimit-Reset: 1706097600   // Unix time when the window resets
```

When the limit is reached, the API returns `429 Too Many Requests` with a `Retry-After` header in seconds. The PWA reads `Retry-After` and waits instead of retrying immediately.

#### HTTP Status Code Reference

| Status | Used For |
| --- | --- |
| `200 OK` | Successful GET, PUT, PATCH |
| `201 Created` | Successful POST that creates a resource |
| `204 No Content` | Successful DELETE with no body (soft delete returns 200 with message) |
| `400 Bad Request` | Validation error or malformed request |
| `401 Unauthorized` | Token missing, invalid, or expired |
| `403 Forbidden` | Valid token, but the role has no access |
| `404 Not Found` | Resource does not exist or is soft-deleted |
| `409 Conflict` | Duplicate data (e.g. service already exists for that date) |
| `422 Unprocessable` | Business rule blocked the action (e.g. export blocked by missing consent) |
| `423 Locked` | Account locked after repeated failed logins |
| `429 Too Many Requests` | Rate limit reached |
| `500 Internal Server Error` | Unhandled server error (logged, details hidden from client) |

#### API Versioning Strategy

- All endpoints use the `/api/v1/` prefix.
- Breaking changes (renaming fields, removing endpoints, changing behavior) move to `/api/v2/`.
- Non-breaking changes (new fields, new endpoints) stay in `/api/v1/`.
- `/v1` keeps running for at least 3 months after `/v2` ships. Deprecated endpoints return `Deprecation: true` and `Sunset: <date>` headers.
- `GET /api/v1/meta/version` returns the minimum app version the PWA must have.

#### Endpoint Summary

| Method | Path | Auth | Roles | Description |
| --- | --- | --- | --- | --- |
| POST | /auth/invites | Yes | admin | Invite a user by email |
| POST | /auth/accept-invite | No | - | Set password from invite token |
| POST | /auth/login | No | - | Log in, returns access and refresh tokens |
| POST | /auth/refresh | No (refresh token) | - | Rotate refresh token, return new pair |
| POST | /auth/logout | Yes | all | Revoke refresh token |
| GET | /users/me | Yes | all | Current profile |
| PATCH | /users/me | Yes | all | Update own name or password |
| GET | /users/me/export | Yes | all | Export own data (JSON) |
| DELETE | /users/me | Yes | all | Request account deletion (soft delete and anonymize) |
| GET | /users | Yes | admin | List users |
| GET | /dashboard/summary | Yes | admin, intercessor | Dashboard widgets |
| GET | /services | Yes | admin, intercessor, viewer | List services |
| POST | /services | Yes | admin | Create service |
| PATCH | /services/{id} | Yes | admin | Update service, slide deadline |
| GET | /prayer-requests | Yes | admin, intercessor | List with sort, filter, search |
| POST | /prayer-requests | Yes | admin, intercessor | Create prayer request |
| GET | /prayer-requests/{id} | Yes | admin, intercessor | Detail |
| PUT | /prayer-requests/{id} | Yes | admin, intercessor | Full update |
| PATCH | /prayer-requests/{id} | Yes | admin, intercessor | Partial update |
| DELETE | /prayer-requests/{id} | Yes | admin | Soft delete |
| GET | /prayer-requests/{id}/follow-ups | Yes | admin, intercessor | Follow-up timeline |
| POST | /prayer-requests/{id}/follow-ups | Yes | admin, intercessor | Log follow-up |
| PATCH | /follow-ups/{id} | Yes | admin, owner | Correct a follow-up |
| GET | /praise-reports | Yes | admin, intercessor | List with sort, filter, search |
| POST | /praise-reports | Yes | admin, intercessor | Create praise report (optional source follow-up) |
| GET | /praise-reports/{id} | Yes | admin, intercessor | Detail |
| PUT | /praise-reports/{id} | Yes | admin, intercessor | Full update |
| PATCH | /praise-reports/{id} | Yes | admin, intercessor | Partial update |
| DELETE | /praise-reports/{id} | Yes | admin | Soft delete |
| POST | /ai/summaries | Yes | admin | Generate draft summaries for a service and kind |
| PATCH | /ai/summaries/{id} | Yes | admin | Edit or approve or reject a draft |
| GET | /presentations | Yes | admin, intercessor, viewer | List presentation sets |
| POST | /presentations | Yes | admin | Create a presentation set |
| GET | /presentations/{id} | Yes | admin, intercessor, viewer\* | Detail (\*viewer: approved only) |
| PATCH | /presentations/{id} | Yes | admin | Reorder, remove, or edit slides |
| POST | /presentations/{id}/exports | Yes | admin | Start export job (png or pdf) |
| GET | /presentations/{id}/exports/{exportId} | Yes | admin, intercessor, viewer\* | Job status and signed download link |
| GET | /services/{id}/booth-shifts | Yes | admin, intercessor | Roster for a service |
| POST | /services/{id}/booth-shifts | Yes | admin | Create shift |
| POST | /booth-shifts/{id}/assignments | Yes | admin | Assign intercessor to shift |
| DELETE | /booth-assignments/{id} | Yes | admin | Remove assignment |
| POST | /booth-assignments/{id}/swap-requests | Yes | intercessor (own) | Request swap |
| PATCH | /swap-requests/{id} | Yes | admin | Approve or decline swap |
| GET | /meta/version | No | - | Minimum supported app version |

#### Endpoint: POST /api/v1/prayer-requests

**Description:** Create a prayer request. **Auth Required:** Yes **Role Access:** `admin`, `intercessor`

**Request Body:**

```json
{
  "service_id": "uuid",
  "category_id": "uuid",
  "requester_name": "string, optional",
  "requester_gender": "male | female | unspecified",
  "title": "string",
  "content": "string",
  "is_urgent": false,
  "display_consent": "yes | anonymous | no",
  "received_at": "ISO 8601 datetime, optional, defaults to now"
}
```

**Validation Rules:**

| Field | Type | Required | Rules |
| --- | --- | --- | --- |
| service\_id | UUID | No | Must exist if sent |
| category\_id | UUID | Yes | Must be an active prayer category |
| requester\_name | string | No | max 100 |
| requester\_gender | enum | No | default unspecified |
| title | string | Yes | min 1, max 255 |
| content | string | Yes | min 1, max 5000 |
| is\_urgent | boolean | No | default false |
| display\_consent | enum | No | default no |

**Response 201:** Single resource format, including `id`.

**Error Responses:**

| Status | Error Code | Condition |
| --- | --- | --- |
| 400 | `VALIDATION_ERROR` | Invalid field |
| 401 | `UNAUTHORIZED` | Token missing or expired |
| 403 | `FORBIDDEN` | Role is viewer |
| 409 | `DUPLICATE_REQUEST` | Same requester and similar title within 7 days (client may resend with `confirm_duplicate: true`) |

#### Endpoint: GET /api/v1/prayer-requests

**Description:** List prayer requests with sorting, filtering, and search. **Auth Required:** Yes **Role Access:** `admin`, `intercessor`

**Query Parameters:**

| Param | Type | Default | Description |
| --- | --- | --- | --- |
| page | integer | 1 | Page number |
| limit | integer | 20 | Items per page (max 100) |
| service\_id | UUID | - | Filter by service |
| category\_id | UUID | - | Filter by category |
| gender | string | - | `male`, `female`, `unspecified` |
| urgent | boolean | - | `true` returns urgent only |
| status | string | - | `open`, `in_prayer`, `answered`, `closed` |
| consent | string | - | `yes`, `anonymous`, `no` |
| q | string | - | Search in title, requester name, and content |
| sort\_by | string | `received_at` | `received_at`, `category`, `gender`, `is_urgent` |
| sort\_order | string | `desc` | `asc` or `desc` |

**Notes:** When `sort_by=is_urgent`, urgent records come first, then by `received_at` descending.

#### Endpoint: POST /api/v1/ai/summaries

**Description:** Generate draft summaries grouped by category. Only records with consent `yes` or `anonymous` are used. **Auth Required:** Yes **Role Access:** `admin`

**Request Body:**

```json
{
  "service_id": "uuid",
  "kind": "prayer | praise",
  "language": "en | id",
  "max_words_per_item": 40
}
```

**Response 201:** A list of draft summaries (one per category), each with `source_ids`, `ai_text`, `status: draft`, `model_name`, and `prompt_version`.

**Error Responses:**

| Status | Error Code | Condition |
| --- | --- | --- |
| 422 | `NO_ELIGIBLE_RECORDS` | No records with consent for this service |
| 422 | `AI_PROVIDER_TIMEOUT` | Provider did not answer within 15 seconds; no draft saved |
| 503 | `AI_PROVIDER_UNAVAILABLE` | Provider error; retry later |

#### Endpoint: POST /api/v1/presentations/{id}/exports

**Description:** Start an export job. Runs in the background. **Auth Required:** Yes **Role Access:** `admin`

**Request Body:**

```json
{
  "format": "png | pdf"
}
```

**Response 202:** Job created. Poll `GET /presentations/{id}/exports/{exportId}` until `status` is `done` or `failed`.

**Error Responses:**

| Status | Error Code | Condition |
| --- | --- | --- |
| 422 | `CONSENT_MISSING` | A slide includes an item without display consent |
| 422 | `SUMMARY_NOT_APPROVED` | A summary slide is still a draft |
| 422 | `EMPTY_PRESENTATION` | No slides to export |

---

### 6.5 Project Structure

```
legacy-intercessor/
├── backend/                              # Go API
│   ├── cmd/api/main.go                   # Entry point
│   ├── internal/
│   │   ├── config/                       # Typed config from environment
│   │   ├── platform/                     # db, storage, logger, errors, response, ratelimit
│   │   ├── auth/                         # handler, service, repository, middleware
│   │   ├── users/
│   │   ├── dashboard/
│   │   ├── services/                     # Saturday service records
│   │   ├── prayer/                       # prayer requests
│   │   ├── praise/                       # praise reports
│   │   ├── followup/                     # urgent follow-up log
│   │   ├── ai/                           # provider interface, prompts, redaction
│   │   ├── presentation/                 # slide builder, export jobs
│   │   ├── booth/                        # shifts, assignments, swaps
│   │   └── audit/
│   ├── db/
│   │   ├── migrations/                   # golang-migrate files
│   │   └── queries/                      # sqlc query files
│   ├── templates/
│   │   ├── prayer/slide.html + slide.css # Prayer template (1920 x 1080)
│   │   └── praise/slide.html + slide.css # Praise template (1920 x 1080)
│   └── tests/                            # integration and render tests
├── frontend/                             # Quasar PWA
│   ├── src/
│   │   ├── boot/                         # axios instance, Sentry, i18n
│   │   ├── components/                   # RecordCard, UrgentBadge, FilterChips, SlidePreview
│   │   ├── layouts/                      # MainLayout (mobile drawer and bottom bar)
│   │   ├── pages/                        # Dashboard, Prayer, Praise, Summaries, Presentations, Booth, Settings
│   │   ├── router/
│   │   ├── stores/                       # Pinia: auth, filters, dashboard
│   │   ├── services/api.ts               # Typed API client, token refresh, Retry-After handling
│   │   ├── i18n/                         # id-ID and en-US
│   │   └── css/quasar.variables.scss     # Brand tokens (see Section 11.2)
│   ├── public/icons/                     # PWA icons 192 and 512 px
│   ├── public/fonts/                     # Self-hosted fonts (licence checked)
│   ├── quasar.config.js                  # PWA mode and build settings
│   └── tests/                            # Vitest and Playwright
├── deploy/
│   ├── docker-compose.yml                # api, web, postgres, caddy
│   └── Caddyfile
├── .github/workflows/                    # ci.yml, deploy-staging.yml, deploy-prod.yml
├── .env.example
└── README.md
```

#### Environment Variables (.env.example)

```bash
# ================================================================
# APPLICATION
# ================================================================
APP_ENV=development            # development | staging | production
APP_PORT=8080
APP_TIMEZONE=Asia/Jakarta
CORS_ORIGINS=https://app.legacy-intercessor.example

# ================================================================
# DATABASE
# ================================================================
DATABASE_URL=postgres://user:password@localhost:5432/legacy_intercessor?sslmode=disable

# ================================================================
# AUTH
# ================================================================
JWT_ACCESS_SECRET=
JWT_REFRESH_SECRET=
JWT_ACCESS_TTL=1h
JWT_REFRESH_TTL=168h
BCRYPT_COST=12
INVITE_TTL=72h

# ================================================================
# RATE LIMIT
# ================================================================
RATE_LIMIT_PER_MINUTE=100

# ================================================================
# AI PROVIDER
# ================================================================
AI_PROVIDER=                   # openai | gemini | claude (decided in Q-02)
AI_API_KEY=
AI_MODEL=
AI_TIMEOUT_SECONDS=15

# ================================================================
# OBJECT STORAGE
# ================================================================
STORAGE_ENDPOINT=
STORAGE_BUCKET=
STORAGE_ACCESS_KEY=
STORAGE_SECRET_KEY=
SIGNED_URL_TTL=10m

# ================================================================
# RENDERER
# ================================================================
CHROME_BIN=/usr/bin/chromium
EXPORT_TIMEOUT_SECONDS=30

# ================================================================
# MONITORING
# ================================================================
SENTRY_DSN=
LOG_LEVEL=info
```

> Secrets are never committed. Staging and production values live in the deployment environment only.

### 6.6 Third-Party Integrations

| Service | Purpose | SDK / Library | Environment | Notes |
| --- | --- | --- | --- | --- |
| LLM provider (one of OpenAI, Gemini, Claude) | Category summaries | Official Go SDK or HTTP client behind an interface | Staging and production | Choose one (Q-02). Confirm the provider does not train on API data. |
| S3-compatible storage (Cloudflare R2 or MinIO) | Exports, template assets | AWS S3 Go SDK | All | Private bucket, signed URLs only |
| Headless Chromium | Slide rendering | chromedp | All | Runs in the API container; fonts installed in the image |
| Sentry | Error monitoring | sentry-go, @sentry/vue | All | DSN in environment; PII scrubbing on |
| Caddy | HTTPS and reverse proxy | Caddy 2 | Staging and production | Automatic certificates |
| Uptime monitor | Availability check | Any hosted uptime service | Production | Checks /api/v1/meta/version every minute |
| Google Fonts or self-hosted fonts | Typography | Font files | All | Self-host so exports render without network access |
| WhatsApp Business API | Reminders | REST | Post-launch | Needs a verified business account |
| Firebase Cloud Messaging | Push notifications | Firebase SDK | Post-launch | Optional; only if push is chosen over WhatsApp |

---

## 7. Coding Standards

### 7.1 General Principles

- Readable beats clever. A new intercessor-developer should understand a file in one reading.
- One responsibility per file and per function.
- No commented-out code in the main branch.
- Every feature ships with its tests and its API documentation update.
- The PRD is the source of truth. If code and PRD disagree, fix one of them in the same pull request.

### 7.2 Backend Standards (Go)

**Naming conventions**

| Element | Convention | Example |
| --- | --- | --- |
| Packages | Short, lowercase, single word | `prayer`, `followup` |
| Exported types and functions | PascalCase | `PrayerService`, `CreateRequest` |
| Unexported identifiers | camelCase | `validateConsent` |
| Sentinel errors | `Err` prefix | `ErrNotFound` |
| Files | snake\_case | `prayer_service.go` |
| JSON fields | snake\_case | `display_consent` |

**Rules**

```go
// Every exported function has a doc comment that starts with its name.
// Handlers call services; services call repositories. Handlers never touch the database.
// Responses use typed DTOs, never raw database models or map[string]any.
// Soft delete: set deleted_at = now(). Never run DELETE on business tables.
// Configuration is loaded once at startup into a typed struct. No hardcoded values.
// Errors are AppError values with a code. Handlers map codes to HTTP status.
// Every function that does I/O takes context.Context as its first argument.
// Never log request content, names, tokens, or passwords.
```

### 7.3 Frontend Standards (Vue 3 with Quasar)

- Use Vue 3 Composition API with `<script setup lang="ts">` in every component.
- Components never call `fetch` or `axios` directly. All calls go through `services/api.ts`.
- Pinia stores hold shared state (session, filters, dashboard). Local UI state stays in the component.
- Use Quasar components (`q-table`, `q-card`, `q-chip`, `q-btn`) before writing custom ones.
- All user-visible strings come from i18n files. No hardcoded text in templates.
- Tap targets at least 44 px. Use `q-page-sticky` for primary actions on mobile.
- Brand colors come from `quasar.variables.scss` only. No hex codes inside components.
- Dates display in WIB (Asia/Jakarta) and use a single formatting utility.

### 7.4 API Response Helper (Go)

```go
// Use these helpers in every handler. Do not write JSON maps by hand.
func OK(c *gin.Context, msg string, data any)        { /* status 200, standard envelope */ }
func Created(c *gin.Context, msg string, data any)   { /* status 201, standard envelope */ }
func Paginated(c *gin.Context, msg string, data any, meta PageMeta) { /* status 200 with meta */ }
func Fail(c *gin.Context, err error)                 { /* maps AppError to envelope and status */ }
```

### 7.5 Git Workflow

| Branch | Purpose | Deploys To |
| --- | --- | --- |
| `main` | Production-ready code | Production (manual approval) |
| `develop` | Integration branch | Staging (automatic) |
| `feature/<name>` | New feature | Preview only |
| `fix/<name>` | Bug fix | Preview only |
| `hotfix/<name>` | Urgent production fix, branched from `main` | Production after review |

- Commit messages follow Conventional Commits, for example `feat(prayer): add urgent badge`.
- Every pull request needs one review and passing CI.
- Squash merge into `develop`. Merge `develop` into `main` only after a staging check.
- Do not deploy to production on a Saturday before 12:00 WIB, to avoid changes right before the service.

### 7.6 Linting and Formatting Tools

| Area | Tool | Purpose |
| --- | --- | --- |
| Go formatting | gofmt and goimports | Consistent code style |
| Go linting | golangci-lint (errcheck, govet, staticcheck, gosec) | Bugs and security issues |
| TypeScript and Vue | ESLint with Vue and TypeScript plugins | Code quality |
| Formatting | Prettier | Consistent frontend style |
| Pre-commit | Husky with lint-staged | Runs formatters and linters before commit |

---

## 8. Testing Strategy

### 8.1 Testing Pyramid

| Level | Share | What It Covers | Tool |
| --- | --- | --- | --- |
| Unit | About 60% | Services, validation, redaction, pagination logic | Go testing, testify, Vitest |
| Integration | About 25% | Endpoints with real Postgres, auth, RBAC | Go testing with testcontainers |
| Component | About 10% | Vue components, filters, forms | Vitest with Vue Test Utils |
| End-to-end | About 5% | Key flows on phone and desktop viewports | Playwright |

### 8.2 Required Test Cases (Highest Risk First)

| ID | Test | Why It Matters |
| --- | --- | --- |
| T-01 | Redaction: records with consent 'no' never reach the AI provider mock | Prevents private data leaving the system |
| T-02 | Redaction: records with consent 'anonymous' send 'Person A', never a name | Protects identity |
| T-03 | Export is blocked when a slide has consent 'no' | Prevents private data on the videotron |
| T-04 | Export is blocked when a summary is still a draft | Prevents unreviewed AI text on screen |
| T-05 | Viewer role cannot read prayer requests or follow-up notes | Protects sensitive data |
| T-06 | Follow-up notes never appear in AI prompts or exports | Keeps internal notes internal |
| T-07 | Rate limit returns 429 with Retry-After | Protects the API |
| T-08 | Golden-image render test for each template at 1920 x 1080 | Keeps the videotron output stable |
| T-09 | Soft-deleted records do not appear in lists or exports | Data integrity |
| T-10 | Locked account stays locked for 15 minutes | Protects login |

### 8.3 Integration Testing

- Each endpoint has tests for success, validation error, missing token, wrong role, and not-found.
- Tests run against a real PostgreSQL container started with testcontainers, with migrations applied up and down.
- Each test creates its own data and cleans up after itself.

### 8.4 Component and End-to-End Testing

- Component tests cover the urgent badge, filter chips, the consent selector, and the slide preview.
- Playwright E2E runs two viewports: 390 x 844 (phone) and 1440 x 900 (desktop).
- Core E2E flows: log in, add an urgent prayer request, log a follow-up, generate summaries, approve, build a presentation, export PDF, and assign a booth shift.

### 8.5 Coverage Targets

| Area | Target |
| --- | --- |
| Backend unit tests | Over 70% line coverage |
| Backend services (ai, presentation, auth) | Over 85% line coverage |
| Frontend components | Over 60% line coverage |
| Critical flows (T-01 to T-06) | 100% passing before every release |

### 8.6 Testing Tools

| Tool | Purpose |
| --- | --- |
| Go testing and testify | Backend unit and integration tests |
| testcontainers-go | Real PostgreSQL in tests |
| Vitest and Vue Test Utils | Frontend unit and component tests |
| Playwright | End-to-end tests, phone and desktop |
| Lighthouse CI | PWA and performance checks |
| k6 | Load test |
| Image diff (pixelmatch or similar) | Template render comparison |

### 8.7 Load and Performance Testing

- Scenario: 50 virtual users browsing and filtering lists for 5 minutes, plus 3 concurrent exports.
- Pass: p95 under 500 ms for list endpoints, export p95 under 10 seconds, error rate under 0.5%.
- Run before go-live and before any change to the export renderer.

### 8.8 Manual Checklist Before Each Saturday Service

1. Open the app on an Android phone and an iPhone and confirm the dashboard loads.
2. Generate the presentation set and export both PNG and PDF.
3. Open the PDF and PNG and check spelling, names, and slide order.
4. Confirm that no item with consent 'no' appears in the export.
5. Confirm the booth roster shows every shift covered.

---

## 9. Logging, Monitoring and Error Handling

### 9.1 Log Levels

| Level | When to Use | Example |
| --- | --- | --- |
| DEBUG | Local development only | SQL query timing |
| INFO | Normal business events | Export completed, shift assigned |
| WARN | Recoverable problem | AI provider retry, slow query |
| ERROR | Failed operation needing attention | Export renderer crashed |

### 9.2 Log Format (Structured JSON)

```json
{
  "time": "2026-12-12T10:02:11+07:00",
  "level": "INFO",
  "msg": "export completed",
  "request_id": "req_8f21",
  "user_id": "c0a8...",
  "entity": "presentation_export",
  "format": "pdf",
  "slides": 6,
  "duration_ms": 4120
}
```

### 9.3 Events That Must Be Logged

| Event | Fields Logged | Never Logged |
| --- | --- | --- |
| Login success and failure | user\_id, result, IP | Password, token |
| Account lockout | user\_id, locked\_until | - |
| Record create, update, delete | entity, entity\_id, changed field names | Content, names |
| AI call | model, prompt\_version, token counts, latency, result | Prompt text, output text |
| Export job | format, slide count, duration, result | Slide text |
| Invite sent or accepted | role, result | Invite token, email body |

### 9.4 Error Handling Pattern

```go
// internal/platform/errors/errors.go
type AppError struct {
    Code    string // e.g. CONSENT_MISSING
    Status  int    // e.g. 422
    Message string // safe for the client
    Err     error  // internal cause, logged only
}

func (e *AppError) Error() string { return e.Message }
```

The global middleware catches panics and unknown errors, logs them with the request ID, and returns `500 INTERNAL_ERROR` with no internal details.

### 9.5 Monitoring and Alerting

| Signal | Threshold | Action |
| --- | --- | --- |
| API 5xx rate | Over 1% for 5 minutes | Alert to developer chat |
| Export failure rate | Over 5% for 15 minutes | Alert to developer chat |
| AI provider errors | Over 3 in 10 minutes | Alert; fall back to manual summaries |
| Uptime check fails | 2 failed checks in a row | Alert to developer and lead intercessor |
| Disk or memory on VPS | Over 85% | Alert; check renderer memory |
| Saturday window | Any error during 16:00 to 19:00 WIB | Priority alert, on-call developer |

---

## 10. Data Privacy and Compliance

> Prayer content can describe health and family situations. Under UU PDP (Law No. 27 of 2022, in full effect since October 2024), health information is treated as specific personal data. Treat all prayer and follow-up data as high sensitivity.

### 10.1 Data Inventory

| Data Collected | Purpose | Stored In | Retention (proposed) | Sensitive? |
| --- | --- | --- | --- | --- |
| Intercessor name, email | Account and roster | PostgreSQL | While account is active, then 12 months | No |
| Password (hashed) | Login | PostgreSQL | While account is active | Yes |
| Requester name (optional) | Identify request for prayer | PostgreSQL | 12 months after service date | Yes |
| Requester gender | Sorting and filtering | PostgreSQL | 12 months after service date | Yes |
| Prayer and praise content | Prayer ministry and slides | PostgreSQL | 12 months after service date | Yes |
| Follow-up notes and condition | Urgent follow-up | PostgreSQL | 12 months after last follow-up | Yes |
| Display consent | Controls slide use | PostgreSQL | Same as the record | No |
| Exported slides (PNG, PDF) | Videotron | Object storage | 90 days, then deleted | Yes |
| AI requests and responses | Summaries | PostgreSQL and provider (no training) | Draft text kept with the service | Yes |
| Audit logs (field names only) | Accountability | PostgreSQL | 12 months | No |
| Application logs | Debugging | Log store | 90 days | No |

*Retention periods are proposals. Confirm them with church leadership (Q-12).*

### 10.2 User Rights (UU PDP)

| Right | Implementation |
| --- | --- |
| Access (know what data is held) | `GET /api/v1/users/me/export` for intercessors; admin review for requesters |
| Correction | `PATCH` on records; intercessors can correct their own entries |
| Deletion | Admin can soft-delete a record and clear personal fields (anonymize) on request |
| Portability | Export as JSON from the settings screen |
| Objection | Requesters can ask the admin to remove their request from slides and records; admin records the request in the audit log |

> **Requester rights:** Requesters are not app users in v1.0. The admin handles their requests manually through the process in Section 10.4.

### 10.3 Data Security Checklist

- [ ] Passwords hashed with bcrypt (cost factor 12 or higher)
- [ ] HTTPS on every environment that holds real data
- [ ] Database and object storage encrypted at rest (provider setting)
- [ ] Personal and health-related fields never appear in logs or error messages
- [ ] Production data access limited to the admin and tech lead
- [ ] Daily encrypted backups, restore tested once before go-live
- [ ] Breach response plan written and shared with church leadership (who to call, within 72 hours)
- [ ] AI provider contract confirms no training on API data and states the data region

### 10.4 Consent and Removal Process

1. When a request is received, the intercessor asks the requester for display consent: yes, anonymous, or no.
2. The answer is recorded in `display_consent`. The default is 'no' until asked.
3. If the requester later asks for removal, the admin sets consent to 'no', removes the item from future slides, and records the request in the audit log.
4. Removed items are not used in AI summaries or future exports.

### 10.5 Privacy Notice for Intercessors

- [ ] Short internal data notice shown on first login, with a checkbox to acknowledge (not pre-checked)
- [ ] Notice explains what is stored, who can see it, and how long it is kept
- [ ] Notice is in Bahasa Indonesia and English

---

## 11. UI/UX Requirements

### 11.1 Screen List

| ID | Screen | Persona | Priority | Notes |
| --- | --- | --- | --- | --- |
| S-01 | Login | All | P0 | Email and password; lockout message |
| S-02 | Accept Invite | Intercessor, Viewer | P0 | Set password from invite link |
| S-03 | Dashboard | Admin, Intercessor | P0 | Urgent count, slide deadline, next shift, follow-up reminders |
| S-04 | Prayer Request List | Admin, Intercessor | P0 | Sort, filter chips, search, urgent first |
| S-05 | Prayer Request Detail and Form | Admin, Intercessor | P0 | Form for create and edit; timeline of follow-ups |
| S-06 | Follow-Up Form | Admin, Intercessor | P0 | Channel, update type, condition, next action |
| S-07 | Praise Report List | Admin, Intercessor | P0 | Same pattern as S-04 |
| S-08 | Praise Report Detail and Form | Admin, Intercessor | P0 | Includes 'create from follow-up' |
| S-09 | AI Summary Review | Admin | P0 | Draft per category; edit, approve, reject; source IDs |
| S-10 | Presentation Builder | Admin | P0 | Slide list, reorder, preview |
| S-11 | Export and Downloads | Admin, Intercessor, Viewer | P0 | Version list; latest approved first |
| S-12 | Booth Roster | Admin, Intercessor | P0 | Shifts by service; swap request |
| S-13 | Services | Admin | P0 | Create services, set slide deadline |
| S-14 | Users and Invites | Admin | P0 | Invite, role, deactivate |
| S-15 | Settings and Privacy | All | P1 | Profile, export own data, privacy notice |

### 11.2 Design References

- **Design tool:** Figma (file created in Sprint 0)
- **Design system:** Quasar (Material) with custom brand tokens
- **Typography:** Display font per Q-01. Recommended: Futura Bold or Heavy if licensed; otherwise Jost (open source, Futura-style). Body text: Inter or Plus Jakarta Sans (both open source).

**Color tokens**

| Token | Hex | Use | Text Color on It | Contrast |
| --- | --- | --- | --- | --- |
| brand-black | #000000 | Text, app bar, prayer slide background | #FFFFFF | 21:1 |
| brand-white | #FFFFFF | App background, cards, praise slide background | #000000 | 21:1 |
| brand-orange | #FF5500 | Primary buttons, urgent badge, dashboard alert | #000000 | 6.5:1 |
| identity-gold | #E5AD38 | Prayer and praise identity (both use this color) | #000000 | 10.3:1 |
| error-red | #C10015 | Form errors (Quasar negative color, to confirm) | #FFFFFF | 6.4:1 |

> **Accessibility rule:** Use black text on orange and gold. White text on #FF5500 has a contrast of about 3.2:1, which only passes for large text. Use it only for headings of 24 px or larger.

**Slide design rules (1920 x 1080)**

| Element | Rule |
| --- | --- |
| Safe margin | 120 px on all sides (videotron may crop edges) |
| Title | 72 px or larger, Display font, identity gold on black |
| Body text | 36 px or larger, Body font, white on black (prayer) or black on white (praise) |
| Items per slide | Prayer: up to 4. Praise: up to 3. |
| Urgent marker | Small orange bar with the word 'URGENT' in black (prayer only, if consent allows) |
| Images | None in v1.0 |
| Animation | None; slides are static images |

### 11.3 User Flows

```
Open app
  +-- Not logged in -> Login (invite only) -> Dashboard
  +-- Logged in -> Dashboard
        +-- Urgent card -> Prayer detail -> Log follow-up
        +-- Add (+) -> Prayer or Praise form -> Save -> List
        +-- Summaries -> Choose service and kind -> Generate -> Review -> Approve
        +-- Presentations -> Build set -> Preview -> Export PNG or PDF -> Download
        +-- Booth -> Roster -> Request swap (intercessor) or Approve swap (admin)
```

**Summary-to-slide flow:** 1. Admin selects a service and kind. 2. The API filters eligible records. 3. The AI drafts summaries per category. 4. Admin edits and approves each draft. 5. Admin builds the set and checks the preview. 6. Export is unlocked only when all checks pass. 7. The latest approved file is shared with the media team.

---

## 12. Sprint Planning and Timeline

### 12.1 Communication Cadence

| Meeting | Frequency | Duration | Participants | Output |
| --- | --- | --- | --- | --- |
| Pre-service prep call | Every Thursday | 20 min | Admin, intercessors, developer | Slide check, roster check, open issues |
| Sprint planning | Start of each sprint | 60 min | All | Sprint backlog |
| Sprint review and demo | End of each sprint (Sunday) | 45 min | All plus church leadership | Working demo on a phone |
| Sprint retrospective | End of each sprint | 30 min | Team | Two action items |
| Saturday checklist | Every Saturday before 16:00 | 15 min | Admin, media team | Ready or not ready |

**Reporting to stakeholders:** Weekly summary in the team chat every Friday. Escalate risks the same day they appear.

### 12.2 Phases and Milestones

| Phase | Deliverable | Duration | Target Dates |
| --- | --- | --- | --- |
| **Phase 0: Setup** | Repo, CI, Docker, staging, design tokens, font decision | 1 week | 26/10/2026 to 01/11/2026 |
| **Phase 1: MVP build** | All P0 features (Sprints 1 to 3) | 5 weeks | 02/11/2026 to 04/12/2026 |
| **Phase 2: Pilot** | Shadow run: app used in parallel with the spreadsheet | 1 service | Saturday 05/12/2026 |
| **Phase 3: Go-live** | App is the source of truth; slides come from the app | 1 service | Saturday 12/12/2026 |
| **Phase 4: Post-launch** | P1 and P2 backlog and feedback fixes | Ongoing | From 13/12/2026 |

### 12.3 Sprint Breakdown

#### Sprint 0: Setup (26/10/2026 to 01/11/2026)

**Goal:** Every developer can run the project locally and on staging.

| Task | PIC | Estimate | Status |
| --- | --- | --- | --- |
| Repo, branch strategy, and issue labels | Tech Lead | 0.5 day | Todo |
| Quasar PWA scaffold (TypeScript, Pinia, i18n) | Developer | 0.5 day | Todo |
| Go and Gin skeleton with health and version endpoints | Developer | 1 day | Todo |
| PostgreSQL and first migration | Developer | 1 day | Todo |
| Docker Compose and Caddy on staging | Tech Lead | 1 day | Todo |
| CI pipeline (lint, test, build) | Tech Lead | 0.5 day | Todo |
| Sentry in backend and frontend | Developer | 0.5 day | Todo |
| Design tokens and Figma frames | Designer | 1.5 days | Todo |
| Font licence decision (Q-01) | Product Owner | 0.5 day | Todo |

#### Sprint 1: Access and Core Records (02/11/2026 to 15/11/2026)

**Goal:** Intercessors log in and record prayer requests and praise reports.

| Task | PIC | Estimate | Status |
| --- | --- | --- | --- |
| Invite, accept invite, and user roles | Developer | 2 days | Todo |
| Login, refresh rotation, logout, lockout | Developer | 2 days | Todo |
| RBAC middleware and rate limiting | Developer | 1 day | Todo |
| Services CRUD and slide deadline | Developer | 1 day | Todo |
| Prayer request CRUD and categories | Developer | 2 days | Todo |
| Praise report CRUD | Developer | 1.5 days | Todo |
| Dashboard shell (3 widgets) | Developer | 1.5 days | Todo |
| PWA manifest, icons, install prompt | Developer | 1 day | Todo |
| Auth and CRUD tests | Developer | 1.5 days | Todo |

#### Sprint 2: Organize, Summarize, Follow Up, Schedule (16/11/2026 to 29/11/2026)

**Goal:** Records can be sorted and summarized, urgent follow-ups are tracked, and the booth roster works.

| Task | PIC | Estimate | Status |
| --- | --- | --- | --- |
| Sort, filter, and search (F-05) | Developer | 2 days | Todo |
| AI provider interface, redaction, summary endpoint (F-06) | Developer | 3 days | Todo |
| Summary review screen with approve and edit | Developer | 1.5 days | Todo |
| Follow-up log and dashboard reminder (F-08) | Developer | 2 days | Todo |
| Booth shifts, assignments, and swap requests (F-09) | Developer | 3 days | Todo |
| Redaction and consent tests (T-01, T-02, T-06) | Developer | 1 day | Todo |

#### Sprint 3: Slides and Export (30/11/2026 to 04/12/2026)

**Goal:** Prayer and praise slides export to PNG and PDF, and the pilot is ready.

| Task | PIC | Estimate | Status |
| --- | --- | --- | --- |
| Prayer and praise HTML/CSS templates (1920 x 1080) | Designer | 2 days | Todo |
| Presentation builder, reorder, preview | Developer | 1.5 days | Todo |
| Export job, headless Chromium renderer, PNG and PDF | Developer | 2.5 days | Todo |
| Consent and draft-summary export blocks (T-03, T-04) | Developer | 0.5 day | Todo |
| Golden-image render tests (T-08) | Developer | 0.5 day | Todo |
| End-to-end flow on phone and desktop | Developer | 1 day | Todo |

> **Sprint 3 fallback:** If the export pipeline is not ready by 04/12/2026, the 05/12/2026 pilot uses the browser print-to-PDF from the preview screen. The go-live date of 12/12/2026 does not change.

---

## 13. Dependencies

### 13.1 Internal Dependencies

| Task or Feature | Depends On | Notes |
| --- | --- | --- |
| All feature work | F-01 Authentication | Gate for every screen |
| Dashboard widgets (F-02) | Services and records (F-03, F-04) | Widgets need data |
| AI summaries (F-06) | Consent field and eligible-record query (F-03, F-04) | Redaction depends on consent |
| Slide generation (F-07) | Approved summaries (F-06) and templates from design | Templates must be final before export work |
| Praise draft from follow-up | F-04 and F-08 | Link via source\_follow\_up\_id |
| Booth scheduling (F-09) | Four intercessor accounts (F-01) | Accounts must exist first |
| Export rendering | Chromium in the Docker image; font files | Renderer tested in the container |

### 13.2 External Dependencies

| Dependency | Owner | Needed By | Notes |
| --- | --- | --- | --- |
| LLM API account with billing | Lead Intercessor and church treasurer | 16/11/2026 | Provider chosen in Q-02 |
| Object storage account | Tech Lead | 02/11/2026 | Cloudflare R2 or MinIO |
| VPS, domain, or subdomain | Church IT or Tech Lead | 01/11/2026 | Region decided in Q-11 |
| Font licence (if Futura) | Designer | 01/11/2026 | Otherwise use open-source Jost |
| Church approval of consent process | Church leadership | 20/11/2026 | Needed before any slide export |
| Videotron format and resolution | Media team | 20/11/2026 | Confirms 1920 x 1080 PNG or PDF |
| Sentry project | Developer | 01/11/2026 | Free tier is enough for v1.0 |

### 13.3 Library Dependencies

| Library | Purpose | Version | Layer |
| --- | --- | --- | --- |
| quasar, vue, pinia, vue-router, vue-i18n | UI, state, routing, translations | Pin at Sprint 0 | Frontend |
| axios | HTTP client behind services/api.ts | Pin at Sprint 0 | Frontend |
| @sentry/vue | Frontend error tracking | Pin at Sprint 0 | Frontend |
| vitest, @vue/test-utils, playwright | Testing | Pin at Sprint 0 | Frontend |
| gin-gonic/gin | HTTP framework | Pin at Sprint 0 | Backend |
| jackc/pgx/v5 | PostgreSQL driver | Pin at Sprint 0 | Backend |
| sqlc | Generates typed query code | Pin at Sprint 0 | Backend (tool) |
| golang-migrate/migrate | Database migrations | Pin at Sprint 0 | Backend (tool) |
| golang-jwt/jwt/v5 | JWT tokens | Pin at Sprint 0 | Backend |
| golang.org/x/crypto/bcrypt | Password hashing | Pin at Sprint 0 | Backend |
| chromedp/chromedp | Headless Chromium control for export | Pin at Sprint 0 | Backend |
| aws/aws-sdk-go-v2 | S3-compatible storage client | Pin at Sprint 0 | Backend |
| getsentry/sentry-go | Backend error tracking | Pin at Sprint 0 | Backend |
| stretchr/testify, testcontainers-go | Tests | Pin at Sprint 0 | Backend |

> Pin every version in `go.mod` and `package-lock.json` at Sprint 0. Update only in a dedicated pull request.

---

## 14. Risks and Mitigations

| ID | Risk | Likelihood | Impact | Mitigation | Owner |
| --- | --- | --- | --- | --- | --- |
| R-01 | AI summary adds wrong or invented details | Medium | High | Human approval before use; source IDs shown; test with 10 real samples before go-live | Lead Intercessor |
| R-02 | Private prayer content appears on the videotron | Low | Critical | Consent defaults to 'no'; export blocked without consent; preview check before export | Lead Intercessor, Tech Lead |
| R-03 | Sensitive data sent to the AI provider | Low | High | Redaction in code; tests T-01 and T-02; provider has no-training terms | Tech Lead |
| R-04 | Slide layout breaks (fonts, overflow) | Medium | High | Self-hosted fonts; golden-image tests; item limits per slide | Designer, Developer |
| R-05 | Export is slow or uses too much memory on a small VPS | Medium | Medium | One export at a time; 2 GB RAM minimum; 30-second timeout | Tech Lead |
| R-06 | Sprint 3 runs over before 05/12/2026 | High | High | Browser print fallback; go-live date unchanged | Product Owner |
| R-07 | Team keeps using the spreadsheet | Medium | Medium | Shadow run on 05/12/2026; spreadsheet read-only after go-live | Lead Intercessor |
| R-08 | Unstable internet at the venue on Saturday | Medium | High | Prepare before 16:00; cache roster and latest export in the PWA | Developer |
| R-09 | Font licence problem | Medium | Medium | Decide in Sprint 0; use Jost if no licence | Designer |
| R-10 | Scope creep during development | High | High | MVP rule; post-launch backlog | Product Owner |
| R-11 | A booth shift is left uncovered | Medium | High | Roster published 3 days before; in-app reminder; swap approval | Lead Intercessor |
| R-12 | Wrong gender or category entered | Medium | Low | Dropdowns only; edit at any time; review in the pre-service call | Intercessors |
| R-13 | Data breach | Low | Critical | bcrypt, JWT, RBAC, rate limits, no PII in logs, encrypted backups | Tech Lead |

---

## 15. Definition of Done (DoD)

### Feature Level

- [ ] Every acceptance criterion in Section 4.3 passes
- [ ] Unit tests written and passing
- [ ] Integration tests for each new or changed endpoint passing
- [ ] Critical tests T-01 to T-06 pass if the feature touches consent, AI, or roles
- [ ] API documentation (Section 6.4) updated for any endpoint change
- [ ] Tested on Android Chrome and iOS Safari (home screen install) on staging
- [ ] No unhandled errors in Sentry for the feature
- [ ] Reviewed by one other person, all comments resolved
- [ ] Merged into `develop`

### Sprint Level

- [ ] All sprint tasks complete, or each open task has a documented reason
- [ ] Demo runs on staging on a phone without errors
- [ ] Retrospective held and two action items recorded
- [ ] Next sprint backlog groomed

### Release Level (Production)

- [ ] All P0 features meet the feature-level DoD
- [ ] Golden-image and end-to-end tests pass
- [ ] Load test passes the targets in Section 8.7
- [ ] Security review completed (Section 10.3 checklist)
- [ ] Rollback plan ready, including database rollback (`down 1`) tested on staging
- [ ] Monitoring active: Sentry, uptime monitor, alert rules in Section 9.5
- [ ] Internal data notice and consent process approved by church leadership
- [ ] README and deployment guide updated
- [ ] Pilot shadow run (05/12/2026) completed and issues fixed

---

## 16. Open Questions

| ID | Question | Owner | Deadline | Status |
| --- | --- | --- | --- | --- |
| Q-01 | Display font: Futura (needs licence) or a high-contrast serif? Brief lists both. | Designer, Product Owner | 01/11/2026 | Open |
| Q-02 | Which LLM provider (OpenAI, Gemini, or Claude) and what monthly budget? | Lead Intercessor, treasurer | 13/11/2026 | Open |
| Q-03 | Does 'gender' sorting mean the requester's gender, or grouping by a ministry group? | Product Owner | 02/11/2026 | Open. Assumed: requester gender (A-06). |
| Q-04 | Default UI language: Bahasa Indonesia with English option, or the reverse? | Product Owner | 02/11/2026 | Open. Assumed: Bahasa Indonesia default. |
| Q-05 | Who approves what goes on the videotron, and how is consent collected? | Church leadership | 20/11/2026 | Open |
| Q-06 | Videotron input: 16:9 PNG or PDF, and what resolution? | Media team | 20/11/2026 | Open. Assumed: 1920 x 1080 PNG. |
| Q-07 | Booth shift times and number of intercessors per shift? | Lead Intercessor | 13/11/2026 | Open. Assumed: 2 shifts, 2 people each. |
| Q-08 | Default slide deadline time on Saturday? | Lead Intercessor | 02/11/2026 | Open. Assumed: 12:00 WIB. |
| Q-09 | Is a public QR submission form needed after go-live? | Lead Intercessor | 30/11/2026 | Open |
| Q-10 | Who receives alerts outside working hours during the service window? | Tech Lead | 01/11/2026 | Open |
| Q-11 | Hosting region: Indonesia or Singapore? | Tech Lead, church IT | 01/11/2026 | Open |
| Q-12 | Retention period for prayer records and follow-ups: 12 months or other? | Church leadership | 20/11/2026 | Open. Assumed: 12 months. |

---

## 17. Changelog

| Version | Date | Change | Author |
| --- | --- | --- | --- |
| v1.0 | 25/10/2026 | Initial draft generated from the Legacy Intercessor brief and the PRD template. Adapted to Quasar, Go, and PostgreSQL. | \[Your Name\] |

---

## 18. Appendix

### Appendix A: Glossary

| Term | Definition |
| --- | --- |
| Intercessor | Church volunteer who prays for members and records prayer needs |
| Prayer booth | Station at the Saturday service where intercessors pray with people |
| Prayer request | A need submitted for prayer |
| Praise report | A testimony of answered prayer or God's work |
| Urgent | A request marked for immediate attention |
| Follow-up (approach status) | A logged contact with the person behind an urgent request |
| Videotron | Large screen in the church used to show slides |
| Presentation set | An ordered group of slides for one service and one kind |
| Slide deadline | Time by which slides must be exported for the service |
| Display consent | Permission to show a request or report on screen (yes, anonymous, or no) |
| PWA | Progressive Web App: a website that installs to the home screen |
| MVP | Minimum Viable Product: the smallest version that delivers the core value |
| PRD | Product Requirements Document (this document) |
| P0 to P3 | Priority levels: P0 must have, P3 won't have |
| DoD | Definition of Done |
| RACI | Responsible, Accountable, Consulted, Informed |
| AC | Acceptance Criteria |
| RBAC | Role-Based Access Control |
| Soft delete | Record marked with deleted\_at instead of being removed from the database |
| UUID v4 | Random 128-bit identifier used for primary keys |
| Redaction | Removing personal or contact details before data leaves the system |
| Golden-image test | Test that compares a rendered slide with an approved reference image |
| UU PDP | Law No. 27 of 2022 on Personal Data Protection (Indonesia) |
| WIB | Western Indonesia Time (UTC+7, Asia/Jakarta) |

### Appendix B: References

- Legacy Intercessor brief (ideation, 25/10/2026)
- Church devotional app used as the PWA reference: https://devotional.sukawarna-legacy.web.id
- Quasar Framework documentation: https://quasar.dev
- Gin web framework: https://gin-gonic.com
- chromedp (headless Chromium control for Go): https://github.com/chromedp/chromedp
- golang-migrate: https://github.com/golang-migrate/migrate
- sqlc: https://sqlc.dev
- WCAG 2.1 (accessibility guidelines): https://www.w3.org/TR/WCAG21/
- Law No. 27 of 2022 on Personal Data Protection (UU PDP), Indonesia

### Appendix C: Optimization Log (Changes from the Original Ideation)

| Original Idea | Optimized Decision | Why |
| --- | --- | --- |
| Spreadsheet as the main data store | Central database with validation, roles, and audit trail | Prevents duplicate rows and lost edits |
| Manual weekly summaries | AI drafts per category, with human approval | Saves time while keeping accuracy |
| AI output shown directly | Approval gate, source record IDs, and export block on drafts | Prevents unreviewed text on the videotron |
| Redesign the slide each week | Two versioned HTML templates, rendered on the server to PNG and PDF | Same look every week, no manual design |
| Separate native mobile apps | One responsive PWA, installable like the devotional app | One codebase, no app store process |
| Sort by gender | Gender field as a dropdown; meaning confirmed in Q-03 | Clean, consistent data |
| Booth duty coordinated in chat | Roster with capacity, rotation helper, and swap approval | Fewer uncovered shifts |
| Free-text follow-up notes | Structured status, channel, and type, plus a timeline | Consistent, searchable reports |
| Answered prayer is forgotten | One tap creates a praise report draft | Testimonies are not lost |
| Prayer and praise both gold (#E5AD38) | Same identity color, separated by labels and icons | Avoids confusion on the dashboard |
| 'Likely' stack choices | Confirmed stack with pinned versions and fallbacks | Removes guesswork before Sprint 1 |
| Redis from day one | In-memory rate limiting in the MVP | Fewer moving parts to run |
| Member database | Only the fields intercession needs | Lower privacy risk under UU PDP |
| Undecided display font | Decision in Q-01, with licence check and open-source fallback | Avoids a licence issue before launch |
| Public display of raw records | Only approved slides reach the videotron | Protects members' privacy |

> **AI Context Note: read before generating code.** This PRD is the single source of truth. When generating or changing code, follow: Section 6.1 (stack and versions), Section 6.3 (schema), Section 6.4 (API format, status codes, error codes, rate-limit headers), Section 6.5 (structure and .env), Section 7 (coding standards), Section 4.3 (acceptance criteria), Section 2.3 (MVP boundary: do not build what is not in MVP), and Section 10 (privacy: never log personal or health-related data, never send non-consented data to the AI provider). Do not create files outside the Section 6.5 structure. Do not add technologies outside Section 6.1 without approval. Every API response uses the Section 6.4 format and includes rate-limit headers.
