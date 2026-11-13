# Product Requirements Document (PRD)

---

## Document Info

| Field | Value |
|-------|-------|
| **Project Name** | `JagoBridge` |
| **Version** | `v1.3` |
| **Status** | `Ready` |
| **Author** | `Darren` |
| **Team** | `JagoAI` |
| **Created** | `08/10/2026` |
| **Last Updated** | `08/10/2026` |
| **Target Launch** | `Set after all in-scope features are accepted` (single production release, see Section 2.3 and 12.2) |

> **Reference:** Analysis of KroomBridge API Gateway Console (`dokumentasi_kroombridge.txt`).
> This PRD follows the team PRD Template v3.0 (Full Edition).

---

## 1. Overview

### 1.1 Problem Statement

> Our team uses several large language models (LLMs) served through the upstream gateway at
> `https://9router.jagoai.dev/v1`. Today there is no central control over who can use which model,
> how much they can use, or what they used. Access is shared informally, there are no usage limits
> over 5-hour or weekly periods, and simple questions such as "who used which model last week?" or
> "why was my request rejected?" cannot be answered quickly.

**Core Pain Points:**
- Every team member can reach every model. There is no per-person model access control.
- There are no usage limits. One heavy user can consume capacity meant for everyone, with no 5-hour or weekly cap.
- There is no visibility into usage per person, per model, or per time window.
- Individual features (tool calling, image input, JSON output) cannot be restricted per person.
- Model changes upstream must be handled by hand. There is no managed model catalog.

### 1.2 Proposed Solution

JagoBridge is an internal web application that is the single control point for the team's LLM access.
It syncs the model catalog from 9router, lets admins grant models, features, and usage limits to each
person through access profiles and per-user overrides, and exposes an OpenAI-compatible endpoint so
team members can call the models they are allowed to use with their own API key. Every request is
authenticated, checked against access rules and limits, forwarded to 9router, and recorded.

### 1.3 Value Proposition

| For | Who | JagoBridge | Unlike | Because |
|-----|-----|----------|--------|---------|
| Team admins | need to share LLM capacity fairly and safely across the team | JagoBridge | sharing one upstream key with everyone | it gives per-person model access, feature control, 5-hour and weekly limits, and a full usage audit |
| Team members | need reliable access to the models they are allowed to use | JagoBridge | ad-hoc keys with unclear limits | they see their own quota, get their own API key, and can use existing OpenAI-compatible tools |

### 1.4 Competitive Landscape

| Competitor | Strengths | Weaknesses | Our Differentiation |
|-----------|-----------|------------|---------------------|
| KroomBridge (internal reference) | Mature gateway: API keys, rate limiting, packages, usage logs, third-party client support | Built around billing (currency balances, packages, monthly and yearly quota resets). No 5-hour or weekly windows. Model access is set per package, not per person | Per-person overrides on top of profiles, rolling 5-hour and weekly windows, no billing scope |
| Shared upstream key (direct to 9router) | Zero setup | No per-person control, no limits, no per-person audit | Everything above |
| Open-source chat UIs with user management (e.g., Open WebUI, LibreChat) | Polished chat UI, multi-model support | Access and quota features depend on setup; rolling 5-hour and weekly limits usually need custom work | Built around our access rules and quota windows, with a gateway that other tools can call |
| Manual tracking (spreadsheets, chat messages) | Free, familiar | Error-prone, not real-time, cannot enforce limits | Automatic enforcement and real-time usage data |

**Positioning Statement:**
> "JagoBridge is an internal LLM access control and gateway for our team, for admins who need to decide
> who can use which model and how much. Unlike a shared upstream key that gives everyone the same
> unlimited access, we enforce per-person model access, feature entitlements, and 5-hour and weekly
> usage limits, with full visibility."

### 1.5 Monetization Model

**Business Model:** `N/A — Internal Tool`

JagoBridge is used only by our team. It has no billing, subscriptions, or payments. Usage is measured in
weighted tokens for limits and reporting only. Access is controlled by rules (Section 4.3, F-06 and
F-07), not by paid tiers, so there is no paywall or upgrade flow in scope.

### 1.6 Assumptions

| ID | Assumption | Impact if Wrong | Verify By |
|----|-----------|-----------------|-----------|
| A-01 | 9router exposes OpenAI-compatible endpoints: `GET /v1/models` and `POST /v1/chat/completions` (with SSE streaming) | Need an adapter layer and a longer timeline | Tech Lead: test call against `https://9router.jagoai.dev/v1` before Sprint 1 ends |
| A-02 | 9router accepts one team-owned upstream API key | Per-user upstream keys are impossible. Enforcement stays entirely inside JagoBridge (already the design) | Tech Lead with 9router provider |
| A-03 | 9router returns token usage (prompt and completion) in responses, including the final stream chunk when requested | Limits are less accurate. Fallback is estimation (F-09), flagged in usage records | Tech Lead: test streaming and non-streaming calls |
| A-04 | Team size is up to 100 registered users and up to 30 active at the same time | Architecture and load-test targets change | Product Owner |
| A-05 | Usage limits are measured in weighted tokens | If the team wants request-count or cost-based limits, a counting mode must be added | Product Owner (Q-03) |
| A-06 | All users have a company email address and use desktop or mobile browsers | Invitation flow and responsive design need changes | Product Owner |
| A-07 | JagoBridge runs on one server (VPS or cloud VM) that can reach 9router, with a domain and TLS certificate | Infrastructure work is blocked | Tech Lead and infra owner |
| A-08 | There is one organization and one workspace (no multi-tenancy) | Data model needs an organization scope | Product Owner |
| A-09 | Production deployment happens once, after all P0 and P1 features are accepted. Staging is updated continuously during development | Release plan changes if an earlier production release is needed | Product Owner |

---

## 2. Goals & Success Metrics

### 2.1 Goals (In Scope)

- [ ] **G-01** Admins can sync the 9router model catalog and see all upstream models in the app in under 30 seconds (up to 200 models).
- [ ] **G-02** 100% of gateway and playground requests pass through access, feature, and limit checks. No code path forwards a request without them.
- [ ] **G-03** Admins can set rolling 5-hour and weekly token limits per user, enforced within 1% accuracy of recorded usage.
- [ ] **G-04** Admins can decide which person can use which model and which feature. Changes take effect within 60 seconds.
- [ ] **G-05** Every member can see their own remaining 5-hour and weekly quota and their usage history.
- [ ] **G-06** Team members can call allowed models from existing OpenAI-compatible tools by changing only the base URL and API key.
- [ ] **G-07** Every admin action is recorded in an append-only audit log.

### 2.2 Non-Goals (Out of Scope)

- Public self-service sign-up, billing, payments, or subscriptions. JagoBridge is internal only.
- Hosting or running LLM models ourselves. JagoBridge only routes to 9router.
- Endpoints other than model listing and chat completions in release 1 (embeddings, image generation, audio, fine-tuning).
- Multi-tenant or multi-organization support.
- Native mobile apps. The web console is responsive, nothing more.
- Storing full prompt and response content for API traffic. Only usage metadata is stored. Playground chat history is the only exception (Section 10).
- Currency-based pricing or cost reporting. Usage is reported in tokens only.
- Single sign-on (SSO) and Google OAuth. Email and password only in release 1.

### 2.3 MVP Boundary

> **Release model:** JagoBridge goes to production **once**, after every P0 and P1 feature is complete and
> accepted. There is no phased public launch. Staging is updated continuously during development. P2
> items are not part of the first production release.

#### Included in Release 1 (all P0 and P1, required before production deployment):

| Feature Group | Why It Is Included |
|---------------|--------------------|
| Authentication and invitations (F-01, F-02) | Gate for everything. Without it no one can use or administer the app |
| User management and access profiles (F-03, F-04) | Core of "manage access": who exists and what their default rights are |
| Model catalog and sync from 9router (F-05) | Source of every model the team can use |
| Model access control (F-06) | Core requirement: not every user can collect every model |
| Feature entitlements (F-07) | Core requirement: specific features can be applied per user |
| Usage limits: 5-hour and weekly (F-08) | Core requirement: usage limits per window |
| AI gateway, OpenAI-compatible (F-09) | The way the team actually uses the models |
| API key management (F-10) | Each member needs their own key for tools and scripts |
| Usage dashboard and reports (F-11) | Visibility into usage and limit state |
| System settings and health monitoring (F-12, F-13) | Needed to operate the system in production |
| Chat playground (F-14) | Lets team members who do not use code tools use the models |
| Quota warnings (F-15) | Users need to know before they hit a limit |
| Audit log (F-16) | Accountability for access changes |
| Usage export (F-17) | Admins need data outside the app for reviews |

#### Not included in Release 1 (P2 backlog):

| Feature | Reason Deferred | Target Phase |
|---------|-----------------|--------------|
| Two-factor authentication (TOTP) for admins | Team is small and internal. Revisit after launch | Post-release backlog |
| Email notifications for usage limits | In-app warnings (F-15) cover the need for launch | Post-release backlog |
| Embeddings and other endpoints | Chat use case first | Post-release backlog |
| Temporary limit boost (time-boxed extra quota) | Override by raising the user's limit covers the need | Post-release backlog |
| Forgot-password by email | Admin reset covers the need for an internal team | Post-release backlog |
| Team-wide shared quota pool | Needs a design decision first (Q-06) | Post-release backlog |

> **MVP Rule:** A new feature that appears during development goes to the P2 backlog automatically,
> unless the Product Owner approves it in writing and names the trade-off (another item leaves release 1).

### 2.4 Product Metrics (Business KPI)

| Metric | Baseline | Target (30 days after release) | Target (90 days after release) | How to Measure |
|--------|----------|-------------------------------|-------------------------------|----------------|
| Weekly active users (WAU): members with at least one request | 0 | >= 70% of invited users | >= 90% of invited users | Usage events |
| Activation rate: invited users who make a first request within 3 days | - | > 80% | > 90% | Funnel from invitation to first usage event |
| Gateway share of team model traffic | 0% | >= 80% | >= 95% | Compare upstream key usage with JagoBridge usage events |
| Limit-related support requests | - | < 5 per week | < 2 per week | Team feedback channel |
| Feature adoption: members who use API keys or the playground | 0% | > 50% | > 75% | Audit and usage events |
| Internal satisfaction score (survey, 1 to 10) | - | >= 7 | >= 8 | Short in-app or team survey |

### 2.5 Technical Metrics (Engineering KPI)

| Metric | Target | How to Measure |
|--------|--------|----------------|
| Gateway overhead, p50 (time added on top of upstream latency) | < 30 ms | Structured logs (duration breakdown) |
| Gateway overhead, p95 | < 100 ms | Structured logs |
| Time to first token overhead, p95 (streaming) | < 50 ms | Structured logs |
| Management API response time, p95 | < 500 ms | Structured logs |
| Limit check latency, p95 (admission check) | < 50 ms | Structured logs |
| Dashboard first load (Largest Contentful Paint) | < 2.5 s | Browser performance monitoring |
| Frontend error rate (JavaScript errors per session) | < 0.5% | Sentry |
| API error rate (5xx) | < 0.5% | Server monitoring |
| Backend unit test coverage | > 70% | Vitest coverage (v8) |
| Frontend unit test coverage | > 60% | Vitest coverage |
| Build success rate (CI) | > 95% | GitHub Actions |
| Backend uptime | > 99.5% per month | Uptime monitor |
| DB query time, average | < 100 ms | DB monitoring, slow query log |
| Usage accounting accuracy (recorded vs upstream-reported tokens) | 100% for non-estimated requests | Reconciliation query (Section 8.7) |

---

## 3. User & Stakeholder

### 3.1 Target Users

#### Persona 1: Rina, AI Platform Admin
```
Name         : Rina (team lead responsible for AI tooling)
Age          : 28-40
Job          : Manages which team members can use which models and keeps usage fair
Tech Savvy   : High
Goals        : Grant the right models to the right people. Keep shared capacity healthy.
               Answer "who used what" in minutes, not days.
Frustrations : Sharing keys by hand. No way to see usage or stop one person from using
               all the capacity. Changing settings means touching several places.
Device       : Desktop (laptop with large screen)
Context      : Office or home, a few times a day, often right after a team question about limits
```

#### Persona 2: Andi, Developer (Team Member)
```
Name         : Andi (backend developer)
Age          : 22-35
Job          : Uses LLMs daily from IDE assistants, scripts, and internal tools
Tech Savvy   : High
Goals        : Get an API key once and keep using the same tools. Know which models he
               can use and how much quota remains before a long task.
Frustrations : "Rate limited" errors without a reason or a reset time. Not knowing which
               models exist for his account.
Device       : Laptop (primary), phone (occasional checks)
Context      : Coding sessions, often in short bursts throughout the day
```

#### Persona 3: Sari, Analyst (Team Member, Non-Technical)
```
Name         : Sari (business analyst)
Age          : 25-40
Job          : Uses LLMs for drafting, summarizing, and analysis. Does not write code
Tech Savvy   : Medium
Goals        : Chat with allowed models in a simple UI. See her remaining quota and
               understand when it resets.
Frustrations : Not knowing which model to pick. Losing a conversation when a limit is hit.
Device       : Laptop (browser)
Context      : Desk work, daytime, short sessions while writing reports
```

### 3.2 Stakeholders

| Role | Name / Team | Interest |
|------|-------------|----------|
| Product Owner | `[Name]` | Decision maker for features, priorities, and limit policy |
| Tech Lead | `[Name]` | Architecture, tech stack, 9router integration |
| Developer (Backend) | `[Name]` | Gateway, access control, usage accounting |
| Developer (Frontend) | `[Name]` | Admin and member console |
| Designer | `[Name]` | UI consistency, admin and member flows |
| QA | `[Name]` | Quality before staging and production release |
| Team Admin(s) | `[Name]` | Daily operation of access and limits |
| 9router Provider | `[Contact]` | Upstream API, availability, data policy |
| Management | `[Name]` | Cost control, fair capacity, compliance |

### 3.3 RACI Matrix

> R = Responsible (does the work), A = Accountable (one person per row, owns the outcome),
> C = Consulted (asked before the decision), I = Informed (told after the decision)

| Activity | Product Owner | Tech Lead | Developer | Designer | QA |
|----------|:---:|:---:|:---:|:---:|:---:|
| Define requirements | A | C | C | C | I |
| Feature priority and release scope | A | C | I | I | I |
| Access and limit policy values (default limits per profile) | A | C | I | I | I |
| Architecture decisions | C | A | C | I | I |
| Tech stack selection | C | A | C | I | I |
| 9router integration | I | A | R | I | C |
| Backend implementation | I | C | A | I | I |
| Frontend implementation | I | C | A | R | I |
| UI/UX design | C | I | I | A | I |
| Code review | I | A | R | I | I |
| Testing and QA | I | C | C | I | A |
| Deployment to staging | I | A | R | I | C |
| Deployment to production | A | C | R | I | C |
| API documentation | I | C | A | I | I |
| Demo to stakeholders | A | C | I | C | I |

---

## 4. Features & Requirements

### 4.1 Feature Priority (MoSCoW)

| Priority | Label | Meaning |
|----------|-------|---------|
| P0 | **Must Have** | Required. Release 1 cannot ship without it |
| P1 | **Should Have** | Required for release 1 as well (single release model), built after all P0 |
| P2 | **Could Have** | Post-release backlog |
| P3 | **Won't Have** | Not planned |

> Because production deployment happens once (Section 2.3), P0 and P1 both ship in release 1. Priority
> decides build order: all P0 is built and tested before P1 starts.

### 4.2 Feature List

| ID | Feature | Priority | Role Access | Status | PIC | Notes |
|----|---------|----------|-------------|--------|-----|-------|
| F-01 | Authentication & Session | P0 | All | Todo | [Name] | Email and password, rotating refresh tokens |
| F-02 | User Invitation & Onboarding | P0 | Admin | Todo | [Name] | Invite only. First admin created by CLI |
| F-03 | User Management | P0 | Admin | Todo | [Name] | Profile assignment, overrides, deactivation |
| F-04 | Access Profiles | P0 | Admin | Todo | [Name] | Reusable bundles of models, features, limits |
| F-05 | Model Catalog & 9router Sync | P0 | Admin | Todo | [Name] | Sync, enable, rename, token multiplier |
| F-06 | Model Access Control | P0 | Admin (set), All (see own) | Todo | [Name] | Profile grants and per-user allow or deny |
| F-07 | Feature Entitlements | P0 | Admin (set), All (use) | Todo | [Name] | Streaming, tool calling, vision, JSON mode |
| F-08 | Usage Limits (5-Hour & Weekly) | P0 | Admin (set), All (see own) | Todo | [Name] | Rolling windows, weighted tokens, RPM |
| F-09 | AI Gateway (OpenAI-compatible) | P0 | All (via API key) | Todo | [Name] | `/v1/models`, `/v1/chat/completions`, SSE |
| F-10 | API Key Management | P0 | All | Todo | [Name] | Own keys, shown once, hashed storage |
| F-11 | Usage Dashboard & Reports | P0 | All (own), Admin (team) | Todo | [Name] | Gauges, charts, filters |
| F-12 | System Settings | P0 | Admin | Todo | [Name] | Upstream connection test, sync schedule, defaults |
| F-13 | Health & Monitoring | P0 | - | Todo | [Name] | `/health`, Sentry, uptime monitor |
| F-14 | Chat Playground | P1 | All | Todo | [Name] | In-app chat using the same rules as the API |
| F-15 | Quota Warnings | P1 | All | Todo | [Name] | Banners at 80% and 100% |
| F-16 | Audit Log | P1 | Admin | Todo | [Name] | Append-only record of admin and security events |
| F-17 | Usage Export (CSV) | P1 | Admin (team), All (own) | Todo | [Name] | Range-limited export |
| F-18 | Admin Two-Factor Authentication | P2 | Admin | Backlog | - | Post-release |
| F-19 | Limit Warning Emails | P2 | All | Backlog | - | Post-release |
| F-20 | Embeddings and Other Endpoints | P2 | All | Backlog | - | Post-release |

### 4.3 Functional Requirements

> **Conventions used below:** "Member" = any active user with role `member`. "Admin" = role `admin`.
> Error codes refer to the catalog in Section 6.4. Times are stored in UTC and displayed in the default
> timezone from Section F-12.

---

#### F-01: Authentication & Session
**Description:** Team members sign in with email and password. There is no public sign-up. Sessions use a
short-lived access token and a rotating refresh token.

**Requirements:**
- [ ] Sign-in with email and password only. No public registration
- [ ] Access token valid for 60 minutes. Refresh token valid for 7 days and rotated on every refresh
- [ ] Tokens are stored in `httpOnly`, `Secure`, `SameSite=Strict` cookies. They are never stored in `localStorage`
- [ ] Account is locked for 15 minutes after 5 consecutive failed sign-in attempts. The user receives a lockout email
- [ ] New users and users whose password was reset must change their password on first sign-in
- [ ] Reuse of an already-rotated refresh token revokes all refresh tokens of that user and writes an audit entry
- [ ] Passwords are hashed with bcrypt, cost factor 12. Minimum 10 characters, with at least one uppercase letter, one lowercase letter, and one digit
- [ ] Logout revokes the current refresh token on the server and clears cookies

**Acceptance Criteria:**
```gherkin
Scenario: Successful sign-in
  GIVEN an active user with a valid password
  WHEN the user submits email and password on the login page
  THEN the user is redirected to the dashboard
  OR to the change-password page if must_change_password is true
  AND auth cookies are set with httpOnly, Secure, and SameSite=Strict

Scenario: Failed sign-in
  GIVEN the user enters a wrong password
  WHEN the user submits the form
  THEN the message "Invalid email or password" is shown
  AND the same message is shown for an unknown email (no account enumeration)
  AND failed_login_count increases by 1

Scenario: Account lockout
  GIVEN the user has failed to sign in 5 times in a row
  WHEN the user tries again within 15 minutes
  THEN the response is 423 ACCOUNT_LOCKED
  AND the user receives a lockout email

Scenario: Refresh token reuse detected
  GIVEN a refresh token was already rotated
  WHEN the old token is used again
  THEN all refresh tokens of that user are revoked
  AND the user must sign in again
  AND an audit entry "auth.refresh_reuse_detected" is written

Scenario: Expired session
  GIVEN the access token has expired
  WHEN the browser calls a protected endpoint
  THEN the client refreshes the token once and retries the request
  AND if the refresh token is also expired, the user is redirected to the login page
```

---

#### F-02: User Invitation & Onboarding
**Description:** Admins invite team members by email. The invitee sets a name and password through a single-use link.

**Requirements:**
- [ ] Admin enters email, role (`admin` or `member`), and access profile
- [ ] Invitation link is single-use and valid for 72 hours. Only a SHA-256 hash of the token is stored
- [ ] The invitee sets name and password on the accept page and is signed in automatically
- [ ] Admin can resend an invitation (old token is revoked, new token issued) or revoke a pending invitation
- [ ] Inviting an email that already belongs to an active user returns `409 EMAIL_EXISTS`
- [ ] The first admin is created with a server CLI command (`npm run cli -- create-admin`) during setup. There is no UI path to create the first admin

**Acceptance Criteria:**
```gherkin
Scenario: Invite and accept
  GIVEN an admin invites "new@team.example" with profile "Member"
  WHEN the invitee opens the link within 72 hours and sets a valid password
  THEN an active user is created with profile "Member"
  AND must_change_password is false
  AND the invitation is marked accepted

Scenario: Expired invitation
  GIVEN the invitation was created more than 72 hours ago
  WHEN the invitee opens the link
  THEN the page shows "This invitation is no longer valid" with a note to contact an admin
  AND the response error code is INVITATION_INVALID
```

---

#### F-03: User Management
**Description:** Admins manage the team roster, each person's access profile, per-user limit overrides,
and account status.

**Requirements:**
- [ ] List users with search (name, email), filters (status, role, profile), and pagination
- [ ] Change a user's access profile
- [ ] Set per-user limit overrides for the 5-hour limit, weekly limit, and RPM. Empty means "inherit from profile". `0` means "unlimited"
- [ ] Deactivate or reactivate a user. A deactivated user cannot sign in, and all their API keys stop working immediately
- [ ] Reset password: admin sets a temporary password, which is shown once. The user must change it on next sign-in
- [ ] Delete user is a soft delete. API keys are revoked, personal data is anonymized (Section 10), and usage history is kept with an anonymized user reference
- [ ] An admin cannot deactivate or delete their own account, or the last active admin (`422 LAST_ADMIN`)

**Acceptance Criteria:**
```gherkin
Scenario: Deactivation blocks gateway access immediately
  GIVEN a member is actively using an API key
  WHEN an admin deactivates the member
  THEN the next gateway call with that key returns 403 USER_INACTIVE
  AND the cached access state is cleared at the time of deactivation

Scenario: Last admin protection
  GIVEN only one active admin exists
  WHEN that admin tries to deactivate their own account
  THEN the response is 422 LAST_ADMIN
  AND nothing changes
```

---

#### F-04: Access Profiles
**Description:** An access profile is a reusable bundle of allowed models, feature entitlements, and usage
limits. Each user has one profile, and per-user overrides are possible (F-06, F-07, F-08).

**Requirements:**
- [ ] Create, edit, and soft-delete profiles. Profile names are unique
- [ ] A profile sets: allow-all-models flag or a model list; a feature list; 5-hour token limit; weekly token limit; RPM; max output tokens per request
- [ ] Exactly one profile is marked as default. New invitations use it unless the admin chooses another
- [ ] A profile cannot be deleted while users are assigned to it (`409 PROFILE_IN_USE`). The admin must reassign those users first
- [ ] Changes to a profile apply to all its users within 60 seconds
- [ ] For every limit field, `0` means unlimited

**Acceptance Criteria:**
```gherkin
Scenario: Profile change propagates to users
  GIVEN 10 users use profile "Member" with a 5-hour limit of 500,000 weighted tokens
  WHEN the admin changes the limit to 1,000,000
  THEN all 10 users see the new limit within 60 seconds

Scenario: Delete blocked while in use
  GIVEN profile "Trial" is assigned to 2 users
  WHEN the admin deletes "Trial"
  THEN the response is 409 PROFILE_IN_USE
  AND the response lists the number of affected users
```

---

#### F-05: Model Catalog & 9router Sync
**Description:** Imports the model list from 9router. Lets admins decide which models the team can see,
how they are named, and how much each one counts toward usage.

**Requirements:**
- [ ] "Sync now" button, and scheduled sync every 60 minutes by default (configurable in F-12)
- [ ] Sync calls `GET {UPSTREAM_BASE_URL}/models` with the team upstream key
- [ ] New upstream models are added with `is_enabled = false`. An admin must enable them
- [ ] Models that disappear from upstream are set to `is_available = false`. They are never callable, but they are not deleted, so history stays intact
- [ ] Admin can edit `public_name` (unique; lowercase letters, digits, dots, hyphens, slashes; 1 to 100 characters), `display_name`, and `token_multiplier` (0.01 to 100.00)
- [ ] Admin can enable or disable a model. Disabled models are hidden from every member
- [ ] Capabilities (`tool_calling`, `vision_input`, `json_mode`, `context_length`) are read from upstream metadata when available. Admin can override them
- [ ] If sync fails, the last good catalog stays active. A warning banner shows the last successful sync time. The failure is logged at `ERROR`
- [ ] Sync of up to 200 models completes in under 30 seconds
- [ ] Sync result (added, updated, marked unavailable, duration) is shown to the admin and written to the audit log

**Acceptance Criteria:**
```gherkin
Scenario: New upstream model starts disabled
  GIVEN upstream adds a model with id "qwen-coder-32b"
  WHEN the scheduled sync runs
  THEN the model appears in the catalog with is_enabled = false
  AND no member can call it until an admin enables it

Scenario: Model removed upstream
  GIVEN model "old-model" is enabled and was used last week
  WHEN the next sync no longer lists it
  THEN is_available becomes false
  AND gateway calls for "old-model" return 404 MODEL_NOT_FOUND
  AND existing usage records still show "old-model"

Scenario: Sync failure keeps last good catalog
  GIVEN 9router returns HTTP 503 during sync
  WHEN the sync runs
  THEN the catalog is unchanged
  AND a warning banner shows the time of the last successful sync
  AND an ERROR log entry is written with the upstream status code
```

---

#### F-06: Model Access Control
**Description:** Decides which members can use which models. Access is granted through access profiles and
can be adjusted per user.

**Requirements:**
- [ ] Admin edits a profile's model list in a checkbox matrix. The "allow all models" flag overrides the list
- [ ] Admin adds per-user overrides: allow or deny a specific model
- [ ] Effective access follows the precedence rule below: user override, then profile, then default deny
- [ ] A model that is disabled, unavailable, or deleted is denied to everyone, whatever the grants say
- [ ] `GET /v1/models` returns only the models the calling user can use
- [ ] The member UI shows only the models that user can use
- [ ] Access is checked on every gateway request and every playground request
- [ ] A deactivated user is denied all models

**Effective access rule:**
```
function can_use_model(user, model):
    if user.is_active == false:                      return DENY
    if model.deleted_at is set:                      return DENY
    if model.is_enabled == false:                    return DENY
    if model.is_available == false:                  return DENY
    override = user_model_overrides[user.id, model.id]
    if override exists:                              return override.effect    # allow | deny
    if user.access_profile.allow_all_models:         return ALLOW
    if (user.access_profile.id, model.id) listed:    return ALLOW
    return DENY
```

**Acceptance Criteria:**
```gherkin
Scenario: Deny override beats profile allow
  GIVEN profile "Member" allows model "team-coder"
  AND user "Andi" has a "deny" override for "team-coder"
  WHEN Andi calls GET /v1/models
  THEN "team-coder" is not in the list
  AND POST /v1/chat/completions with model "team-coder" returns 403 MODEL_NOT_ALLOWED

Scenario: Allow override adds a model outside the profile
  GIVEN profile "Member" does not allow model "image-gen-1"
  AND user "Sari" has an "allow" override for "image-gen-1"
  WHEN Sari opens the Models page
  THEN "image-gen-1" is listed as available to her

Scenario: Disabled model is blocked for everyone
  GIVEN model "legacy-x" is allowed by profile "Admin"
  AND an admin has disabled "legacy-x"
  WHEN any user calls "legacy-x"
  THEN the response is 404 MODEL_NOT_FOUND
```

---

#### F-07: Feature Entitlements
**Description:** Controls which request capabilities each user can use. Entitlements are separate from model
capabilities. A request needs both: the user is entitled to the feature, and the chosen model supports it.

**Requirements:**
- [ ] The feature catalog is defined in code: `streaming`, `tool_calling`, `vision_input`, `json_mode`. Admins cannot create new feature codes, but they can enable or disable a catalog entry globally
- [ ] Admin assigns features per profile and can override per user (allow or deny), using the same precedence rule as F-06
- [ ] The gateway detects which features a request uses (rules below). If the user is not entitled, the request is rejected with `403 FEATURE_NOT_ENTITLED`
- [ ] If the user is entitled but the model does not support the feature, the request is rejected with `422 MODEL_CAPABILITY_NOT_SUPPORTED`. If the model's capability is unknown, the request is passed through
- [ ] Changes apply within 60 seconds

**Feature detection rules:**

| Feature | Detected When the Request Contains |
|---------|-----------------------------------|
| `streaming` | `"stream": true` |
| `tool_calling` | non-empty `tools` or `functions` field |
| `json_mode` | `response_format` with `type` of `json_object` or `json_schema` |
| `vision_input` | any message content part with `type` of `image_url` |

**Acceptance Criteria:**
```gherkin
Scenario: Feature not entitled
  GIVEN user "Sari" is not entitled to "tool_calling"
  WHEN Sari sends a request with a non-empty "tools" field
  THEN the response is 403 FEATURE_NOT_ENTITLED
  AND the error lists "tool_calling" in the details
  AND nothing is forwarded to 9router

Scenario: Model lacks the capability
  GIVEN user "Andi" is entitled to "vision_input"
  AND model "team-text-only" has capability vision_input = false
  WHEN Andi sends an image in a message to "team-text-only"
  THEN the response is 422 MODEL_CAPABILITY_NOT_SUPPORTED
```

---

#### F-08: Usage Limits (5-Hour & Weekly)
**Description:** Each user has a rolling 5-hour token limit, a rolling weekly token limit, and a requests per
minute (RPM) limit. Values come from the access profile and can be overridden per user.

**Requirements:**
- [ ] Usage is measured in **weighted tokens** per request: `weighted_tokens = ROUND((prompt_tokens + completion_tokens) x token_multiplier)`
- [ ] **5-hour window:** rolling. Sum of weighted tokens in the last 5 hours
- [ ] **Weekly window:** rolling. Sum of weighted tokens in the last 7 days
- [ ] **Admission rule:** a request is rejected before forwarding if usage in either window is already at or above the limit. A request admitted under the limit runs to completion, even if it pushes usage over the limit. The next request is then rejected (Decision D-02, see Q-03)
- [ ] Rejected requests return `429` with `USAGE_LIMIT_5H_EXCEEDED` or `USAGE_LIMIT_WEEKLY_EXCEEDED`. `Retry-After` is the earliest time at which usage drops below the limit
- [ ] RPM is enforced with a sliding 60-second window in Redis. Rejected requests return `429 RATE_LIMIT_EXCEEDED`
- [ ] Each user may have at most 5 requests in flight at the same time (configurable in F-12). Additional requests return `429 CONCURRENCY_LIMIT_EXCEEDED`
- [ ] Every gateway response includes usage headers (Section 6.4)
- [ ] The usage summary API and the UI show used, limit, remaining, and reset time for both windows
- [ ] Usage is recorded for every completed request, including partial usage when a client cancels a stream
- [ ] A limit value of `0` means unlimited. Its usage header value is `-1`

**Retry-After rule:** For a window, the reset time is found by walking that user's usage events oldest first.
Usage events are removed from the window one by one until the remaining usage is below the limit. The
time at which the last removed event leaves the window is the reset time. The same method applies to the
7-day window.

**Acceptance Criteria:**
```gherkin
Scenario: 5-hour limit reached
  GIVEN the user's 5-hour limit is 500,000 and their 5-hour usage is 520,000
  WHEN the user sends a chat request
  THEN the response is 429 USAGE_LIMIT_5H_EXCEEDED
  AND Retry-After shows the seconds until usage drops below 500,000
  AND the request is not forwarded to 9router

Scenario: Window recovers without admin action
  GIVEN the user was blocked by the 5-hour limit
  WHEN older usage events leave the 5-hour window
  THEN the next request is admitted

Scenario: Weekly limit is independent of the 5-hour limit
  GIVEN 5-hour usage is 0 and weekly usage is at its limit
  WHEN the user sends a request
  THEN the response is 429 USAGE_LIMIT_WEEKLY_EXCEEDED

Scenario: Multiplier is applied when recording
  GIVEN model "team-big" has token_multiplier 2.00
  AND a request used 1,000 prompt tokens and 500 completion tokens
  THEN the recorded weighted_tokens is 3,000

Scenario: Concurrency protection
  GIVEN one user sends 10 requests at the same moment
  WHEN the gateway processes them
  THEN at most 5 are admitted in flight
  AND the others receive 429 CONCURRENCY_LIMIT_EXCEEDED
```

---

#### F-09: AI Gateway (OpenAI-Compatible API)
**Description:** The endpoint that team members call with their API key. It follows the OpenAI API format, so
existing SDKs, IDE assistants, and chat clients work after changing only the base URL and key.

**Requirements:**
- [ ] `GET /v1/models` returns the models the caller can use, in OpenAI list format
- [ ] `POST /v1/chat/completions` supports non-streaming responses and streaming (Server-Sent Events, SSE)
- [ ] Requests use `Authorization: Bearer jb_...` with a JagoBridge API key
- [ ] Request pipeline, in this order: (1) API key check, (2) user active check, (3) model resolution, (4) model access, (5) feature entitlement and model capability, (6) RPM and concurrency, (7) usage admission, (8) forward to 9router, (9) record usage
- [ ] The `model` field in the request is the model's `public_name`. It is translated to `upstream_id` before forwarding. The response `model` field is returned as `public_name`
- [ ] The client's API key is never forwarded upstream. The team upstream key is added on the server
- [ ] If `max_tokens` or `max_completion_tokens` is above the profile's `max_output_tokens_per_request` (when that value is above `0`), it is lowered to the profile value and the change is logged
- [ ] For streaming, upstream is asked for usage in the final chunk (`stream_options.include_usage = true`). If no usage arrives, tokens are estimated as `ceil(characters / 4)` and `usage_estimated = true`
- [ ] Timeouts: connect 5 seconds, time to first byte 60 seconds, idle gap during a stream 60 seconds
- [ ] One automatic retry on a connection error before any bytes are sent. No retry after streaming has started
- [ ] Upstream failure returns `502 UPSTREAM_ERROR`. Upstream timeout returns `504 UPSTREAM_TIMEOUT`. Failed requests are recorded with `status = upstream_error` and 0 weighted tokens
- [ ] Gateway error bodies use the OpenAI error format (Section 6.4 exception)
- [ ] If the client disconnects during a stream, the upstream request is cancelled and usage up to that point is recorded with `status = client_cancelled`
- [ ] Before release, the gateway is tested with the OpenAI Node.js and Python SDKs, curl, and at least two third-party chat clients

**Acceptance Criteria:**
```gherkin
Scenario: Successful chat completion
  GIVEN Andi has a valid API key, "team-coder" is allowed, and his usage is under the limit
  WHEN he sends POST /v1/chat/completions with model "team-coder"
  THEN the response is 200 in OpenAI format with model "team-coder"
  AND one usage record is created with weighted_tokens = ROUND((prompt + completion) x multiplier)

Scenario: Revoked key
  GIVEN an API key has been revoked
  WHEN a request is sent with that key
  THEN the response is 401 INVALID_API_KEY
  AND nothing is forwarded to 9router

Scenario: Upstream unavailable
  GIVEN 9router cannot be reached
  WHEN a request is sent
  THEN the response is 502 UPSTREAM_ERROR
  AND a usage record is created with status upstream_error and 0 weighted tokens

Scenario: Client disconnects mid-stream
  GIVEN a streaming response is in progress
  WHEN the client closes the connection after partial output
  THEN the upstream request is cancelled
  AND a usage record is created with status client_cancelled and the tokens generated so far
```

---

#### F-10: API Key Management
**Description:** Each user creates and revokes their own API keys. A key is shown only once.

**Requirements:**
- [ ] Create a key with a name and an optional expiry date (maximum 1 year; default no expiry)
- [ ] Key format: `jb_` followed by 40 random characters. Shown once right after creation, with a copy button
- [ ] Only a SHA-256 hash and an 8-character display prefix are stored
- [ ] Revoking a key takes effect immediately. A revoked key cannot be restored; a new key must be created
- [ ] Maximum 10 active keys per user (`422 API_KEY_LIMIT_REACHED` above this)
- [ ] The key list shows name, prefix, created date, last used time, expiry, and status
- [ ] Admins can view and revoke any user's keys. Admins never see full key values

**Acceptance Criteria:**
```gherkin
Scenario: Create a key
  GIVEN a member has fewer than 10 active keys
  WHEN the member creates a key named "laptop-ide"
  THEN the full key is displayed once
  AND after the page is reloaded only the prefix is visible

Scenario: Revoke a key
  GIVEN a key is in use by an IDE
  WHEN the owner revokes it
  THEN the next request with that key returns 401 INVALID_API_KEY
```

---

#### F-11: Usage Dashboard & Reports
**Description:** Shows usage and limit state for members (their own) and admins (the whole team).

**Requirements:**
- [ ] **Member view:** 5-hour and weekly gauges; usage by model for the last 7 days; last 50 requests (time, model, weighted tokens, status)
- [ ] **Admin view:** team totals; top users and top models; per-user drill-down; latency p50 and p95 and error rate per model
- [ ] Date range filters: last 24 hours, last 7 days, last 30 days, custom range (maximum 90 days)
- [ ] Charts update within 5 seconds of a filter change for 30 days of data
- [ ] Gauge colors: green below 80%, amber from 80% to 99%, red at 100% or above
- [ ] Every chart and list has loading, empty, and error states

**Acceptance Criteria:**
```gherkin
Scenario: Member sees own quota
  GIVEN member Andi used 400,000 of his 500,000 5-hour limit
  WHEN he opens the dashboard
  THEN the 5-hour gauge shows 80% in amber
  AND the reset time is shown in the default timezone

Scenario: Admin filters by range
  GIVEN the admin is on the team usage view
  WHEN the admin selects "Last 30 days"
  THEN totals, top users, and top models update within 5 seconds
```

---

#### F-12: System Settings
**Description:** Operational settings for admins. Secrets are never editable in the UI.

**Requirements:**
- [ ] Upstream base URL and upstream API key are set only through environment variables. The UI shows connection status
- [ ] "Test connection" button calls the upstream `/models` endpoint and shows success or the HTTP status returned
- [ ] Editable settings: default timezone for display (default `Asia/Jakarta`); model sync interval (15 to 1,440 minutes); playground retention in days (7 to 365); maximum in-flight requests per user (1 to 20); default access profile
- [ ] Every settings change is written to the audit log with before and after values
- [ ] The settings page is visible to admins only

**Acceptance Criteria:**
```gherkin
Scenario: Connection test fails
  GIVEN the upstream API key is invalid
  WHEN the admin clicks "Test connection"
  THEN the result shows the upstream HTTP status (401)
  AND no other setting changes
```

---

#### F-13: Health & Monitoring
**Description:** Lets operators and uptime tools know if the system is working.

**Requirements:**
- [ ] `GET /health` (no authentication) checks the database, Redis, and upstream reachability (upstream result cached for 30 seconds)
- [ ] `/health` returns `200` with `status = healthy` or `status = degraded` (upstream down, everything else up). It returns `503` with `status = unhealthy` when the database or Redis is down
- [ ] Sentry captures backend and frontend errors
- [ ] An uptime monitor checks `/health` every minute and alerts on downtime longer than 1 minute
- [ ] Gateway metrics (request count, latency, error rate by model) are shown in the admin usage view (F-11) and written to structured logs

**Acceptance Criteria:**
```gherkin
Scenario: Upstream down is degraded, not down
  GIVEN 9router is unreachable
  WHEN the uptime monitor calls GET /health
  THEN the response is 200 with status "degraded"
  AND the uptime monitor does not raise a downtime alert
```

---

#### F-14: Chat Playground (P1)
**Description:** A chat page in the console. Members talk to allowed models without an API key. It uses the same
rules, limits, and usage accounting as the gateway.

**Requirements:**
- [ ] Member creates a chat session, selects an allowed model, sends messages, and sees streaming output
- [ ] Playground requests go through the same pipeline as F-09 (steps 2 to 9). Usage is recorded with `source = playground`
- [ ] Image upload is available only when the user is entitled to `vision_input` and the model supports it. Accepted types: PNG, JPEG, WebP. Maximum 5 MB per image
- [ ] Uploaded images are stored on the server disk (not in the database) and deleted with their session
- [ ] Sessions can be renamed and deleted. Deleted sessions are soft-deleted and purged after the retention period (F-12)
- [ ] Assistant messages render Markdown with code blocks and a copy button
- [ ] Message content is stored for the chat history only (Section 10). Users can delete their own sessions at any time

**Acceptance Criteria:**
```gherkin
Scenario: Playground respects limits
  GIVEN member Sari has reached her weekly limit
  WHEN she sends a message in the playground
  THEN the message is not sent
  AND she sees "Weekly usage limit reached. Resets on <date/time>"

Scenario: Delete a session
  GIVEN Sari has a saved session
  WHEN she deletes the session
  THEN it disappears from her list
  AND its messages are no longer returned by the API
```

---

#### F-15: Quota Warnings (P1)
**Description:** Warns members before they hit a limit, and explains a rejection when it happens.

**Requirements:**
- [ ] An in-app banner appears when any window (5-hour or weekly) reaches 80%
- [ ] A red banner appears at 100%, showing the window name and reset time
- [ ] When a playground request is rejected for usage, a message shows which window was hit and when it resets
- [ ] API rejections already include the reason and `Retry-After` (F-08)

**Acceptance Criteria:**
```gherkin
Scenario: Warning at 80%
  GIVEN a member's weekly usage reaches 80% of the limit
  WHEN the member opens any page
  THEN an amber banner shows "You have used 80% of your weekly limit"
```

---

#### F-16: Audit Log (P1)
**Description:** A record of important admin and security events. It is append-only.

**Requirements:**
- [ ] Records: sign-in success and failure; lockouts; refresh-token reuse; user create, update, deactivate, delete; password resets; profile changes; model changes; sync runs; feature changes; API key create and revoke; settings changes; invitation create, resend, revoke, accept
- [ ] Each entry stores: actor, action, target type, target ID, before and after state (sensitive fields masked), IP address, user agent, timestamp
- [ ] No edit or delete in the application. Only the retention job removes entries (after 365 days, Q-07)
- [ ] Filters: actor, action, target type, date range. Paginated, newest first

**Acceptance Criteria:**
```gherkin
Scenario: Profile change is recorded
  GIVEN admin Rina changes the weekly limit of profile "Member" from 2,000,000 to 3,000,000
  WHEN Rina opens the audit log filtered by target type "access_profile"
  THEN an entry shows Rina as actor, the before value 2,000,000, and the after value 3,000,000
```

---

#### F-17: Usage Export (P1)
**Description:** Exports usage data as CSV for reviews outside the app.

**Requirements:**
- [ ] Admin exports team usage for a date range (maximum 90 days and 500,000 rows)
- [ ] Members can export their own usage with the same format
- [ ] The export contains: timestamp (UTC), user email, model public name, source, status, prompt tokens, completion tokens, token multiplier, weighted tokens, usage_estimated
- [ ] The export never includes message content
- [ ] Every export is written to the audit log

**Acceptance Criteria:**
```gherkin
Scenario: Range too large
  GIVEN an admin requests an export for 120 days
  WHEN the export is submitted
  THEN the response is 400 VALIDATION_ERROR explaining the 90-day maximum
```

---

### 4.4 Non-Functional Requirements

| Category | Requirement | Target | Priority |
|----------|-------------|--------|----------|
| **Performance** | Gateway overhead (p95, excluding upstream) | < 100 ms | P0 |
| **Performance** | Time to first token overhead (p95, streaming) | < 50 ms | P0 |
| **Performance** | Management API response time (p95) | < 500 ms | P0 |
| **Performance** | Dashboard first load (LCP) | < 2.5 s | P0 |
| **Availability** | Backend uptime (monthly) | > 99.5% | P0 |
| **Security** | Password hashing | bcrypt, cost factor 12 | P0 |
| **Security** | JWT access token expiry | 60 minutes | P0 |
| **Security** | JWT refresh token expiry | 7 days, rotated on each use | P0 |
| **Security** | API keys at rest | SHA-256 hash only | P0 |
| **Security** | Upstream key | Server-side only, never sent to a client | P0 |
| **Security** | HTTPS only | Required in staging and production | P0 |
| **Security** | Rate limiting, management API and login | 100 requests per minute per IP | P0 |
| **Security** | Account lockout | 5 failed attempts, 15-minute lock | P0 |
| **Scalability** | Registered users | Up to 100 | P0 |
| **Scalability** | Active users at the same time | Up to 30 | P0 |
| **Scalability** | Concurrent streams through the gateway | Up to 50 | P1 |
| **Concurrency** | In-flight gateway requests per user | 5 (configurable, 1 to 20) | P0 |
| **Compatibility** | Browsers | Latest two versions of Chrome, Edge, Firefox, Safari | P0 |
| **Compatibility** | Responsive layout | Usable from 375 px width | P0 |
| **Accessibility** | Keyboard navigation and contrast | WCAG 2.1 AA for core flows | P1 |
| **Observability** | Gateway requests logged with request ID | 100% | P0 |
| **Localization** | UI language | English. All strings externalized for future translation | P0 |
| **Data** | Usage event retention | 180 days (Q-07) | P0 |
| **Data** | Audit log retention | 365 days (Q-07) | P0 |

---

## 5. User Stories

### Epic 1: Accounts & Access

| ID | User Story | Priority | Story Points |
|----|-----------|----------|-------------|
| US-01 | As an **admin**, I want to **invite a team member by email with a chosen profile** so that **they can join without a public sign-up** | P0 | 3 |
| US-02 | As a **new member**, I want to **accept my invitation and set a password** so that **I can start using JagoBridge** | P0 | 2 |
| US-03 | As a **member**, I want to **sign in and change my temporary password** so that **my account is secure** | P0 | 2 |
| US-04 | As an **admin**, I want to **deactivate a member** so that **they lose access immediately when they leave** | P0 | 2 |
| US-05 | As a **member**, I want to **sign out** so that **my session ends on shared machines** | P0 | 1 |

### Epic 2: Model Governance

| ID | User Story | Priority | Story Points |
|----|-----------|----------|-------------|
| US-06 | As an **admin**, I want to **sync the model list from 9router** so that **the catalog matches what is available upstream** | P0 | 3 |
| US-07 | As an **admin**, I want to **enable, rename, and weight a model** so that **the team sees clear names and usage counts fairly** | P0 | 3 |
| US-08 | As an **admin**, I want to **grant models to an access profile** so that **groups of people get the right models at once** | P0 | 3 |
| US-09 | As an **admin**, I want to **allow or deny one model for one person** so that **exceptions are easy to handle** | P0 | 2 |
| US-10 | As a **member**, I want to **see only the models I can use** so that **I am not confused by models I cannot call** | P0 | 2 |

### Epic 3: Features & Limits

| ID | User Story | Priority | Story Points |
|----|-----------|----------|-------------|
| US-11 | As an **admin**, I want to **turn features such as tool calling and vision on or off per person** so that **capabilities match each person's role** | P0 | 3 |
| US-12 | As an **admin**, I want to **set 5-hour and weekly token limits in a profile** so that **no one uses more than their share** | P0 | 3 |
| US-13 | As an **admin**, I want to **override one person's limits** so that **a special case does not need a new profile** | P0 | 2 |
| US-14 | As a **member**, I want to **see my remaining 5-hour and weekly quota** so that **I can plan long tasks** | P0 | 3 |
| US-15 | As a **member**, I want to **get a warning before I reach a limit** so that **I am not surprised mid-task** | P1 | 2 |

### Epic 4: Gateway & Keys

| ID | User Story | Priority | Story Points |
|----|-----------|----------|-------------|
| US-16 | As a **member**, I want to **create my own API key** so that **my tools can call JagoBridge** | P0 | 2 |
| US-17 | As a **developer**, I want to **use the OpenAI SDK with JagoBridge's base URL** so that **I change only two settings** | P0 | 5 |
| US-18 | As a **developer**, I want to **receive streamed responses** so that **my IDE shows output as it is generated** | P0 | 3 |
| US-19 | As a **member**, I want to **see why a request was rejected and when it resets** so that **I know when to try again** | P0 | 2 |

### Epic 5: Visibility & Compliance

| ID | User Story | Priority | Story Points |
|----|-----------|----------|-------------|
| US-20 | As an **admin**, I want to **see team usage by person and by model** so that **I can spot heavy use early** | P0 | 5 |
| US-21 | As an **admin**, I want to **export usage as CSV** so that **I can review it outside the app** | P1 | 2 |
| US-22 | As an **admin**, I want to **search the audit log** so that **I can explain any access change** | P1 | 3 |
| US-23 | As a **non-technical member**, I want to **chat with allowed models in a playground** so that **I can use the models without writing code** | P1 | 5 |
| US-24 | As a **member**, I want to **delete my playground history** so that **my chats are not kept longer than I want** | P1 | 1 |

---

## 6. Technical Architecture

> **Note for AI:** This section is the main reference for all technical decisions. Stay consistent with the
> tech stack, naming conventions, architecture pattern, folder structure, and API response format defined here.

### 6.1 Tech Stack

| Layer | Technology | Version | Notes |
|-------|-----------|---------|-------|
| **Frontend** | React + TypeScript (Vite) | React 18.3+, Vite 5+ | Single-page admin and member console, responsive |
| **Routing** | React Router | 6.x | Route guards by role |
| **UI** | Tailwind CSS + shadcn/ui | Tailwind 3.4+ | Shared components and design tokens (Section 11.2) |
| **Data fetching** | TanStack Query | 5.x | Caching, loading and error states |
| **Charts** | Recharts | 2.12+ | Usage charts and gauges |
| **Forms and validation** | React Hook Form + Zod | 7.x / 3.x | Client-side validation mirrors server rules |
| **Backend** | Node.js + Express + TypeScript | Node.js 20 LTS, Express 4.19+ | REST API and AI gateway |
| **Validation (server)** | Zod | 3.x | Request, response, and config schemas |
| **Migrations and queries** | Knex.js | 3.x | Migrations with `up` and `down`; queries in repositories |
| **Database** | PostgreSQL | 15+ | Primary data store |
| **Cache and rate limiting** | Redis (ioredis) | 7+ | RPM sliding window, in-flight counters, access-state cache |
| **Auth** | JWT (jsonwebtoken) + bcrypt (bcryptjs) | - | Access and refresh tokens in httpOnly cookies |
| **Upstream HTTP client** | Node.js fetch (undici) | Node 20 built-in | Streaming proxy to 9router |
| **Email** | Nodemailer | 6.x | Invitations and lockout notices (SMTP provider, Q-11) |
| **Logging** | pino | 9.x | Structured JSON logs |
| **Monitoring** | Sentry (@sentry/node, @sentry/react) + uptime monitor | - | Errors and availability |
| **Deployment** | VPS with Docker Compose + Nginx | - | Environments: staging and production |
| **Reverse proxy and TLS** | Nginx + Let's Encrypt | - | HTTPS only |
| **CI/CD** | GitHub Actions | - | Lint, test, build, deploy |
| **Mobile** | N/A | - | Responsive web only (Section 2.2) |

> **Changes from template:** The Flutter mobile stack is replaced by a React web console. The FastAPI (Python)
> backend is replaced by a Node.js backend (Express with TypeScript). PostgreSQL is kept. Knex replaces Alembic
> and keeps the rule that every migration has a working rollback (Section 6.3). The reference product is a browser
> console and team members use browsers, so there is no mobile app. The Node.js choices are confirmed in Q-13.

### 6.2 System Architecture

```
+-------------------------------------------------------------------------+
|                              CLIENT LAYER                               |
|   Web Console (React)                   |   OpenAI-compatible clients    |
|   Admin and member pages                |   (SDKs, IDE tools, chat UIs)  |
+-------------------+---------------------+---------------+----------------+
                    | HTTPS, auth cookies                 | HTTPS, Bearer jb_...
                    v                                     v
+-------------------------------------------------------------------------+
|                      NGINX (TLS termination, HTTPS only)                |
+-------------------------------+-----------------------------------------+
                                |
+-------------------------------v-----------------------------------------+
|                          Node.js API (Express)                          |
|   /api/v1/*  Management API             /v1/*  AI Gateway               |
|   auth, users, profiles, models,        key auth -> user active ->      |
|   features, keys, usage, audit,         model access -> features ->     |
|   settings, playground                  RPM and concurrency -> usage    |
|                                         admission -> forward -> record  |
+--------+------------------------------+----------------------+----------+
         |                              |                      |
   +-----v------+               +-------v-------+      +-------v---------+
   | PostgreSQL |               |     Redis     |      |    9router      |
   | (primary)  |               | RPM counters, |      | upstream LLMs   |
   |            |               | in-flight,    |      | OpenAI-compat.  |
   |            |               | access cache  |      |                 |
   +------------+               +---------------+      +-----------------+
```

**Key architecture rules:**
- The management API and the AI gateway share one codebase and one database, but live in separate route groups with separate middleware.
- Access rules, feature checks, and limit checks live in **one service** (`gateway/pipeline.ts`). The gateway and the playground both call it. No route re-implements these checks.
- Usage is recorded by the same service after each request. Recording never blocks the response to the client longer than necessary.
- The upstream key is read only by the upstream client module. It is never passed to a template, logged, or returned.

### 6.3 Database Schema

#### Design Decisions:
- **Soft delete:** Mutable business tables use soft delete (`deleted_at`). Hard delete is not used for them.
- **Audit fields:** Mutable business tables have `created_at`, `updated_at`, `created_by`, `updated_by`.
- **Exceptions to soft delete and audit fields:**
  - `usage_events` and `audit_logs` are append-only. Only the retention job deletes rows, and only past the retention period.
  - Junction tables (`profile_models`, `profile_features`, `user_model_overrides`, `user_feature_overrides`) use composite keys and have `created_at` and `created_by`. They are hard-deleted when a grant is removed.
  - `refresh_tokens` and `user_invitations` use `revoked_at` and `expires_at` instead of `deleted_at`.
- **UUID:** All primary keys are UUID v4 (`gen_random_uuid()`).
- **Naming:** snake_case for tables and columns.
- **Charset:** UTF-8 (PostgreSQL default).
- **Usage unit:** Weighted tokens. The multiplier is snapshotted on each usage event, so changing a model's multiplier later does not rewrite past usage.
- **Limits:** A limit value of `0` means unlimited. For users, `NULL` means "inherit from profile".
- **API keys:** Stored as SHA-256 hashes only. The full key is never stored.
- **Feature catalog:** Defined in code and seeded by migration. Admins toggle, they do not create codes.
- **Table creation order:** `users` is created first (without the profile foreign key). `access_profiles` is created next, then the foreign key on `users.access_profile_id` is added with `ALTER TABLE`.

#### DDL Schema:

```sql
-- ================================================================
-- TABLE: users
-- ================================================================
CREATE TABLE users (
    id                              UUID            PRIMARY KEY DEFAULT gen_random_uuid(),
    name                            VARCHAR(100)    NOT NULL,
    email                           VARCHAR(255)    NOT NULL,
    password_hash                   VARCHAR(255)    NOT NULL,                  -- bcrypt, cost 12
    role                            VARCHAR(20)     NOT NULL DEFAULT 'member'
                                    CHECK (role IN ('admin', 'member')),
    access_profile_id               UUID            NULL,                      -- FK added below
    limit_5h_tokens_override        BIGINT          NULL,                      -- NULL = inherit, 0 = unlimited
    limit_weekly_tokens_override    BIGINT          NULL,                      -- NULL = inherit, 0 = unlimited
    limit_rpm_override              INTEGER         NULL,                      -- NULL = inherit, 0 = unlimited
    is_active                       BOOLEAN         NOT NULL DEFAULT true,
    must_change_password            BOOLEAN         NOT NULL DEFAULT true,
    failed_login_count              INTEGER         NOT NULL DEFAULT 0,
    locked_until                    TIMESTAMP       NULL,
    last_login_at                   TIMESTAMP       NULL,

    -- Soft delete
    deleted_at                      TIMESTAMP       NULL,

    -- Audit fields
    created_at                      TIMESTAMP       NOT NULL DEFAULT NOW(),
    updated_at                      TIMESTAMP       NOT NULL DEFAULT NOW(),
    created_by                      UUID            NULL REFERENCES users(id),
    updated_by                      UUID            NULL REFERENCES users(id),

    CONSTRAINT uq_users_email UNIQUE (email)
);

CREATE INDEX idx_users_role               ON users(role);
CREATE INDEX idx_users_is_active          ON users(is_active);
CREATE INDEX idx_users_access_profile_id  ON users(access_profile_id);
CREATE INDEX idx_users_deleted_at         ON users(deleted_at) WHERE deleted_at IS NULL;


-- ================================================================
-- TABLE: access_profiles
-- ================================================================
CREATE TABLE access_profiles (
    id                              UUID            PRIMARY KEY DEFAULT gen_random_uuid(),
    name                            VARCHAR(100)    NOT NULL,
    description                     TEXT            NULL,
    allow_all_models                BOOLEAN         NOT NULL DEFAULT false,
    limit_5h_tokens                 BIGINT          NOT NULL DEFAULT 0 CHECK (limit_5h_tokens >= 0),
    limit_weekly_tokens             BIGINT          NOT NULL DEFAULT 0 CHECK (limit_weekly_tokens >= 0),
    limit_rpm                       INTEGER         NOT NULL DEFAULT 0 CHECK (limit_rpm >= 0),
    max_output_tokens_per_request   INTEGER         NOT NULL DEFAULT 0 CHECK (max_output_tokens_per_request >= 0),
    is_default                      BOOLEAN         NOT NULL DEFAULT false,

    -- Soft delete
    deleted_at                      TIMESTAMP       NULL,

    -- Audit fields
    created_at                      TIMESTAMP       NOT NULL DEFAULT NOW(),
    updated_at                      TIMESTAMP       NOT NULL DEFAULT NOW(),
    created_by                      UUID            NULL REFERENCES users(id),
    updated_by                      UUID            NULL REFERENCES users(id),

    CONSTRAINT uq_access_profiles_name UNIQUE (name)
);

-- Only one default profile among active profiles
CREATE UNIQUE INDEX uq_access_profiles_default
    ON access_profiles(is_default)
    WHERE is_default = true AND deleted_at IS NULL;

ALTER TABLE users
    ADD CONSTRAINT fk_users_access_profile
    FOREIGN KEY (access_profile_id) REFERENCES access_profiles(id) ON DELETE RESTRICT;


-- ================================================================
-- TABLE: features  (catalog defined in code; admins toggle only)
-- ================================================================
CREATE TABLE features (
    id              UUID            PRIMARY KEY DEFAULT gen_random_uuid(),
    code            VARCHAR(50)     NOT NULL,        -- streaming | tool_calling | vision_input | json_mode
    name            VARCHAR(100)    NOT NULL,
    description     TEXT            NULL,
    is_enabled      BOOLEAN         NOT NULL DEFAULT true,

    -- Soft delete
    deleted_at      TIMESTAMP       NULL,

    -- Audit fields
    created_at      TIMESTAMP       NOT NULL DEFAULT NOW(),
    updated_at      TIMESTAMP       NOT NULL DEFAULT NOW(),
    created_by      UUID            NULL REFERENCES users(id),
    updated_by      UUID            NULL REFERENCES users(id),

    CONSTRAINT uq_features_code UNIQUE (code)
);


-- ================================================================
-- TABLE: refresh_tokens  (token rotation pattern)
-- ================================================================
CREATE TABLE refresh_tokens (
    id                  UUID            PRIMARY KEY DEFAULT gen_random_uuid(),
    user_id             UUID            NOT NULL REFERENCES users(id) ON DELETE CASCADE,
    token_hash          VARCHAR(64)     NOT NULL,                    -- SHA-256 hex
    expires_at          TIMESTAMP       NOT NULL,
    revoked_at          TIMESTAMP       NULL,                        -- NULL = still valid
    revoked_reason      VARCHAR(20)     NULL
                        CHECK (revoked_reason IN ('rotated', 'logout', 'reuse', 'admin')),
    created_at          TIMESTAMP       NOT NULL DEFAULT NOW(),
    user_agent          VARCHAR(255)    NULL,

    CONSTRAINT uq_refresh_tokens_hash UNIQUE (token_hash)
);

CREATE INDEX idx_refresh_tokens_user_id ON refresh_tokens(user_id);


-- ================================================================
-- TABLE: user_invitations
-- ================================================================
CREATE TABLE user_invitations (
    id                  UUID            PRIMARY KEY DEFAULT gen_random_uuid(),
    email               VARCHAR(255)    NOT NULL,
    role                VARCHAR(20)     NOT NULL DEFAULT 'member'
                        CHECK (role IN ('admin', 'member')),
    access_profile_id   UUID            NOT NULL REFERENCES access_profiles(id) ON DELETE RESTRICT,
    token_hash          VARCHAR(64)     NOT NULL,                    -- SHA-256 of the invite token
    expires_at          TIMESTAMP       NOT NULL,                    -- created_at + 72 hours
    accepted_at         TIMESTAMP       NULL,
    revoked_at          TIMESTAMP       NULL,
    created_at          TIMESTAMP       NOT NULL DEFAULT NOW(),
    created_by          UUID            NOT NULL REFERENCES users(id),

    CONSTRAINT uq_user_invitations_token UNIQUE (token_hash)
);

CREATE INDEX idx_user_invitations_email ON user_invitations(email);


-- ================================================================
-- TABLE: profile_features  (junction)
-- ================================================================
CREATE TABLE profile_features (
    profile_id      UUID        NOT NULL REFERENCES access_profiles(id) ON DELETE CASCADE,
    feature_id      UUID        NOT NULL REFERENCES features(id) ON DELETE CASCADE,
    created_at      TIMESTAMP   NOT NULL DEFAULT NOW(),
    created_by      UUID        NULL REFERENCES users(id),
    PRIMARY KEY (profile_id, feature_id)
);


-- ================================================================
-- TABLE: models  (catalog synced from 9router)
-- ================================================================
CREATE TABLE models (
    id                  UUID            PRIMARY KEY DEFAULT gen_random_uuid(),
    upstream_id         VARCHAR(255)    NOT NULL,            -- id from 9router /v1/models
    public_name         VARCHAR(100)    NOT NULL,            -- name clients send in requests
    display_name        VARCHAR(255)    NOT NULL,
    provider_label      VARCHAR(100)    NULL,                -- owned_by from upstream, if provided
    capabilities        JSONB           NOT NULL DEFAULT '{}'::jsonb,
                        -- e.g. {"tool_calling": true, "vision_input": false, "json_mode": true, "context_length": 128000}
    token_multiplier    NUMERIC(6, 2)   NOT NULL DEFAULT 1.00 CHECK (token_multiplier > 0),
    is_enabled          BOOLEAN         NOT NULL DEFAULT false,
    is_available        BOOLEAN         NOT NULL DEFAULT true,   -- false when missing from last sync
    last_synced_at      TIMESTAMP       NULL,

    -- Soft delete
    deleted_at          TIMESTAMP       NULL,

    -- Audit fields
    created_at          TIMESTAMP       NOT NULL DEFAULT NOW(),
    updated_at          TIMESTAMP       NOT NULL DEFAULT NOW(),
    created_by          UUID            NULL REFERENCES users(id),
    updated_by          UUID            NULL REFERENCES users(id),

    CONSTRAINT uq_models_upstream_id UNIQUE (upstream_id),
    CONSTRAINT uq_models_public_name UNIQUE (public_name)
);

CREATE INDEX idx_models_enabled ON models(is_enabled, is_available) WHERE deleted_at IS NULL;


-- ================================================================
-- TABLE: profile_models  (junction: which profile can use which model)
-- ================================================================
CREATE TABLE profile_models (
    profile_id      UUID        NOT NULL REFERENCES access_profiles(id) ON DELETE CASCADE,
    model_id        UUID        NOT NULL REFERENCES models(id) ON DELETE CASCADE,
    created_at      TIMESTAMP   NOT NULL DEFAULT NOW(),
    created_by      UUID        NULL REFERENCES users(id),
    PRIMARY KEY (profile_id, model_id)
);


-- ================================================================
-- TABLE: user_model_overrides  (per-user allow or deny)
-- ================================================================
CREATE TABLE user_model_overrides (
    user_id         UUID        NOT NULL REFERENCES users(id) ON DELETE CASCADE,
    model_id        UUID        NOT NULL REFERENCES models(id) ON DELETE CASCADE,
    effect          VARCHAR(10) NOT NULL CHECK (effect IN ('allow', 'deny')),
    created_at      TIMESTAMP   NOT NULL DEFAULT NOW(),
    created_by      UUID        NULL REFERENCES users(id),
    PRIMARY KEY (user_id, model_id)
);


-- ================================================================
-- TABLE: user_feature_overrides  (per-user allow or deny)
-- ================================================================
CREATE TABLE user_feature_overrides (
    user_id         UUID        NOT NULL REFERENCES users(id) ON DELETE CASCADE,
    feature_id      UUID        NOT NULL REFERENCES features(id) ON DELETE CASCADE,
    effect          VARCHAR(10) NOT NULL CHECK (effect IN ('allow', 'deny')),
    created_at      TIMESTAMP   NOT NULL DEFAULT NOW(),
    created_by      UUID        NULL REFERENCES users(id),
    PRIMARY KEY (user_id, feature_id)
);


-- ================================================================
-- TABLE: api_keys
-- ================================================================
CREATE TABLE api_keys (
    id              UUID            PRIMARY KEY DEFAULT gen_random_uuid(),
    user_id         UUID            NOT NULL REFERENCES users(id) ON DELETE RESTRICT,
    name            VARCHAR(100)    NOT NULL,
    key_prefix      VARCHAR(12)     NOT NULL,                -- display only, e.g. "jb_a1b2c3d4"
    key_hash        VARCHAR(64)     NOT NULL,                -- SHA-256 hex of the full key
    last_used_at    TIMESTAMP       NULL,
    expires_at      TIMESTAMP       NULL,
    revoked_at      TIMESTAMP       NULL,

    -- Soft delete
    deleted_at      TIMESTAMP       NULL,

    -- Audit fields
    created_at      TIMESTAMP       NOT NULL DEFAULT NOW(),
    updated_at      TIMESTAMP       NOT NULL DEFAULT NOW(),
    created_by      UUID            NULL REFERENCES users(id),
    updated_by      UUID            NULL REFERENCES users(id),

    CONSTRAINT uq_api_keys_hash UNIQUE (key_hash)
);

CREATE INDEX idx_api_keys_user_id ON api_keys(user_id);


-- ================================================================
-- TABLE: usage_events  (append-only, metadata only, no prompt content)
-- ================================================================
CREATE TABLE usage_events (
    id                  UUID            PRIMARY KEY DEFAULT gen_random_uuid(),
    request_id          VARCHAR(64)     NOT NULL,
    user_id             UUID            NOT NULL REFERENCES users(id) ON DELETE RESTRICT,
    api_key_id          UUID            NULL REFERENCES api_keys(id) ON DELETE SET NULL,
    model_id            UUID            NULL REFERENCES models(id) ON DELETE SET NULL,
    model_public_name   VARCHAR(100)    NOT NULL,            -- snapshot at request time
    source              VARCHAR(20)     NOT NULL CHECK (source IN ('api', 'playground')),
    status              VARCHAR(20)     NOT NULL
                        CHECK (status IN ('success', 'upstream_error', 'client_cancelled')),
    prompt_tokens       INTEGER         NOT NULL DEFAULT 0,
    completion_tokens   INTEGER         NOT NULL DEFAULT 0,
    token_multiplier    NUMERIC(6, 2)   NOT NULL,            -- snapshot at request time
    weighted_tokens     BIGINT          NOT NULL DEFAULT 0,
    usage_estimated     BOOLEAN         NOT NULL DEFAULT false,
    latency_ms          INTEGER         NULL,
    created_at          TIMESTAMP       NOT NULL DEFAULT NOW()
);

CREATE INDEX idx_usage_events_user_created  ON usage_events(user_id, created_at DESC);
CREATE INDEX idx_usage_events_model_created ON usage_events(model_id, created_at DESC);
CREATE INDEX idx_usage_events_created_at    ON usage_events(created_at);


-- ================================================================
-- TABLE: audit_logs  (append-only)
-- ================================================================
CREATE TABLE audit_logs (
    id              UUID            PRIMARY KEY DEFAULT gen_random_uuid(),
    actor_user_id   UUID            NULL REFERENCES users(id) ON DELETE SET NULL,
    action          VARCHAR(100)    NOT NULL,            -- e.g. "user.deactivate", "model.sync"
    target_type     VARCHAR(50)     NOT NULL,            -- e.g. "user", "access_profile", "model"
    target_id       VARCHAR(100)    NULL,
    before_state    JSONB           NULL,                -- sensitive fields masked
    after_state     JSONB           NULL,                -- sensitive fields masked
    ip_address      INET            NULL,
    user_agent      VARCHAR(255)    NULL,
    created_at      TIMESTAMP       NOT NULL DEFAULT NOW()
);

CREATE INDEX idx_audit_logs_actor_created  ON audit_logs(actor_user_id, created_at DESC);
CREATE INDEX idx_audit_logs_target         ON audit_logs(target_type, target_id);
CREATE INDEX idx_audit_logs_created_at     ON audit_logs(created_at DESC);


-- ================================================================
-- TABLE: system_settings  (key-value, admin editable settings)
-- ================================================================
CREATE TABLE system_settings (
    key             VARCHAR(100)    PRIMARY KEY,
    value           JSONB           NOT NULL,
    updated_at      TIMESTAMP       NOT NULL DEFAULT NOW(),
    updated_by      UUID            NULL REFERENCES users(id)
);


-- ================================================================
-- TABLE: chat_sessions  (playground)
-- ================================================================
CREATE TABLE chat_sessions (
    id                  UUID            PRIMARY KEY DEFAULT gen_random_uuid(),
    user_id             UUID            NOT NULL REFERENCES users(id) ON DELETE RESTRICT,
    title               VARCHAR(255)    NOT NULL DEFAULT 'New chat',
    model_id            UUID            NULL REFERENCES models(id) ON DELETE SET NULL,
    model_public_name   VARCHAR(100)    NULL,

    -- Soft delete (purged by retention job)
    deleted_at          TIMESTAMP       NULL,

    -- Audit fields
    created_at          TIMESTAMP       NOT NULL DEFAULT NOW(),
    updated_at          TIMESTAMP       NOT NULL DEFAULT NOW(),
    created_by          UUID            NULL REFERENCES users(id),
    updated_by          UUID            NULL REFERENCES users(id)
);

CREATE INDEX idx_chat_sessions_user_id ON chat_sessions(user_id) WHERE deleted_at IS NULL;


-- ================================================================
-- TABLE: chat_messages  (playground)
-- ================================================================
CREATE TABLE chat_messages (
    id                  UUID            PRIMARY KEY DEFAULT gen_random_uuid(),
    session_id          UUID            NOT NULL REFERENCES chat_sessions(id) ON DELETE CASCADE,
    role                VARCHAR(20)     NOT NULL CHECK (role IN ('system', 'user', 'assistant')),
    content             TEXT            NOT NULL,
    attachment_path     VARCHAR(500)    NULL,                -- image on server disk, if any
    usage_event_id      UUID            NULL REFERENCES usage_events(id) ON DELETE SET NULL,
    created_at          TIMESTAMP       NOT NULL DEFAULT NOW()
);

CREATE INDEX idx_chat_messages_session_created ON chat_messages(session_id, created_at);
```

#### Table Relationships:

| Table | Relationship | Table | Type | On Delete |
|-------|-------------|-------|------|-----------|
| `users` | belongs to | `access_profiles` | N:1 | RESTRICT |
| `user_invitations` | belongs to | `access_profiles` | N:1 | RESTRICT |
| `profile_features` | links | `access_profiles` and `features` | N:M | CASCADE |
| `profile_models` | links | `access_profiles` and `models` | N:M | CASCADE |
| `user_model_overrides` | links | `users` and `models` | N:M | CASCADE |
| `user_feature_overrides` | links | `users` and `features` | N:M | CASCADE |
| `refresh_tokens` | belongs to | `users` | N:1 | CASCADE |
| `api_keys` | belongs to | `users` | N:1 | RESTRICT |
| `usage_events` | belongs to | `users`, `api_keys`, `models` | N:1 | RESTRICT / SET NULL |
| `audit_logs` | belongs to | `users` (actor) | N:1 | SET NULL |
| `chat_sessions` | belongs to | `users`, `models` | N:1 | RESTRICT / SET NULL |
| `chat_messages` | belongs to | `chat_sessions` | N:1 | CASCADE |

#### ERD (Mermaid):

```mermaid
erDiagram
    access_profiles ||--o{ users : "assigned to"
    access_profiles ||--o{ profile_models : "allows"
    access_profiles ||--o{ profile_features : "entitles"
    models ||--o{ profile_models : "granted in"
    features ||--o{ profile_features : "granted in"
    users ||--o{ user_model_overrides : "has"
    models ||--o{ user_model_overrides : "overridden for"
    users ||--o{ user_feature_overrides : "has"
    features ||--o{ user_feature_overrides : "overridden for"
    users ||--o{ refresh_tokens : "owns"
    users ||--o{ api_keys : "owns"
    api_keys ||--o{ usage_events : "produces"
    users ||--o{ usage_events : "incurs"
    models ||--o{ usage_events : "served by"
    users ||--o{ audit_logs : "acts in"
    users ||--o{ chat_sessions : "owns"
    chat_sessions ||--o{ chat_messages : "contains"
    access_profiles ||--o{ user_invitations : "offered in"

    users {
        UUID id PK
        VARCHAR email UK
        VARCHAR role "admin | member"
        UUID access_profile_id FK
        BIGINT limit_5h_tokens_override "NULL = inherit"
        BIGINT limit_weekly_tokens_override "NULL = inherit"
        INTEGER limit_rpm_override "NULL = inherit"
        BOOLEAN is_active
        TIMESTAMP deleted_at
    }
    access_profiles {
        UUID id PK
        VARCHAR name UK
        BOOLEAN allow_all_models
        BIGINT limit_5h_tokens "0 = unlimited"
        BIGINT limit_weekly_tokens "0 = unlimited"
        INTEGER limit_rpm "0 = unlimited"
        INTEGER max_output_tokens_per_request
        BOOLEAN is_default
    }
    models {
        UUID id PK
        VARCHAR upstream_id UK
        VARCHAR public_name UK
        JSONB capabilities
        NUMERIC token_multiplier
        BOOLEAN is_enabled
        BOOLEAN is_available
    }
    features {
        UUID id PK
        VARCHAR code UK
        BOOLEAN is_enabled
    }
    usage_events {
        UUID id PK
        UUID user_id FK
        UUID api_key_id FK
        UUID model_id FK
        VARCHAR source
        VARCHAR status
        INTEGER prompt_tokens
        INTEGER completion_tokens
        BIGINT weighted_tokens
        TIMESTAMP created_at
    }
```

#### Migration Management (Knex):

```bash
# Apply migrations
npm run migrate:latest        # apply all pending migrations (knex migrate:latest)
npm run migrate:status        # show applied and pending migrations

# Rollback
npm run migrate:rollback      # roll back the last batch (knex migrate:rollback)
```

Each migration file exports both `up()` and `down()`. A migration without a working `down()` is not merged.

**Mandatory migration rules:**
1. Do not edit a migration file that has already run in production
2. One migration per PR, so it is easy to review and roll back
3. Always test the `down()` function in staging before merging to `main`
4. A new column on a table with data: add it as `NULL` first, backfill the data, then set `NOT NULL` (three separate steps)
5. Do not `DROP` a column or table directly. Soft-deprecate it for at least one release first
6. The seed migration creates the four default features and the default access profiles (values in Section 16, Q-08)

**Rollback Procedure (Production Emergency):**
```
1. Notify the team that a rollback is happening (team chat channel)
2. Put the console in read-only mode (feature flag GATEWAY_ENABLED=false) so no new usage is recorded
3. npm run migrate:rollback
4. Deploy the previous backend and frontend images
5. Verify GET /health returns 200 (healthy or degraded)
6. Turn the gateway back on and check usage recording
7. Investigate the root cause before the next deployment
```

---

### 6.4 API Contract

#### Standard Response Format (Management API `/api/v1/*`)

```json
// Success: single resource
{
  "status": "success",
  "message": "Human-readable success message",
  "data": {}
}

// Success: paginated list
{
  "status": "success",
  "message": "Data retrieved successfully",
  "data": [],
  "meta": {
    "page": 1,
    "limit": 20,
    "total": 100,
    "total_pages": 5,
    "has_next": true,
    "has_prev": false
  }
}

// Error
{
  "status": "error",
  "message": "Human-readable error message",
  "error_code": "SNAKE_CASE_ERROR_CODE",
  "errors": {
    "field_name": ["Error message for this field"]
  }
}
```

#### Gateway Response Format (`/v1/*`): Exception for OpenAI Compatibility

> **Exception to the standard format:** The gateway follows the OpenAI API format so SDKs and third-party
> clients keep working. The `error_code` is still available, inside `error.code`.

```json
// Error from the gateway
{
  "error": {
    "message": "Usage limit reached for the last 5 hours. Try again in 1812 seconds.",
    "type": "rate_limit_error",
    "code": "USAGE_LIMIT_5H_EXCEEDED",
    "param": null
  }
}
```

| HTTP Status | `error.type` | Used For |
|-------------|--------------|----------|
| 400 | `invalid_request_error` | Malformed request, unknown parameter values |
| 401 | `authentication_error` | Missing, invalid, or revoked API key |
| 403 | `permission_error` | Model not allowed, feature not entitled, user inactive |
| 404 | `not_found_error` | Model not found or not available |
| 422 | `invalid_request_error` | Model does not support a requested capability |
| 429 | `rate_limit_error` | RPM, concurrency, or usage window limit reached |
| 502 | `api_error` | Upstream (9router) failure |
| 504 | `api_error` | Upstream timeout |
| 500 | `api_error` | Unhandled server error |

#### Rate Limit Response Headers

Every response, management API and gateway, includes these headers:

```
X-RateLimit-Limit: 30           // RPM limit of the user (-1 = unlimited)
X-RateLimit-Remaining: 27       // requests left in the current minute window
X-RateLimit-Reset: 1728384060   // Unix timestamp when the minute window resets
X-Usage-5h-Remaining: 380000    // weighted tokens left in the 5-hour window (-1 = unlimited)
X-Usage-Weekly-Remaining: 1620000  // weighted tokens left in the 7-day window (-1 = unlimited)
```

When a limit is reached (`429 Too Many Requests`):
```
HTTP/1.1 429 Too Many Requests
Retry-After: 1812
```

**Client requirement:** Read `Retry-After` and wait. Do not retry immediately. The web console and the playground
must show the reset time from `Retry-After` to the user.

#### Error Code Catalog

| Error Code | HTTP Status | Condition |
|-----------|-------------|-----------|
| `VALIDATION_ERROR` | 400 | A field is missing or invalid |
| `NO_FIELDS_PROVIDED` | 400 | PATCH with an empty body |
| `INVITATION_INVALID` | 400 | Invitation expired, already used, or revoked |
| `INVALID_CREDENTIALS` | 401 | Wrong email or password |
| `UNAUTHORIZED` | 401 | Access token missing or expired |
| `REFRESH_TOKEN_INVALID` | 401 | Refresh token not found |
| `REFRESH_TOKEN_EXPIRED` | 401 | Refresh token expired. User must sign in again |
| `REFRESH_TOKEN_REVOKED` | 401 | Refresh token already rotated or revoked (reuse detected) |
| `INVALID_API_KEY` | 401 | API key missing, unknown, revoked, or expired |
| `FORBIDDEN` | 403 | Role does not allow this action |
| `ACCOUNT_INACTIVE` | 403 | Account is deactivated (sign-in) |
| `USER_INACTIVE` | 403 | Account is deactivated (gateway) |
| `MODEL_NOT_ALLOWED` | 403 | User is not allowed to use this model |
| `FEATURE_NOT_ENTITLED` | 403 | User is not entitled to a requested feature |
| `NOT_FOUND` | 404 | Resource not found |
| `MODEL_NOT_FOUND` | 404 | Model unknown, disabled, or unavailable |
| `EMAIL_EXISTS` | 409 | Email already belongs to an active user |
| `PROFILE_IN_USE` | 409 | Profile is assigned to users and cannot be deleted |
| `LAST_ADMIN` | 422 | Action would leave no active admin |
| `API_KEY_LIMIT_REACHED` | 422 | User already has 10 active keys |
| `MODEL_CAPABILITY_NOT_SUPPORTED` | 422 | Model does not support the requested feature |
| `ACCOUNT_LOCKED` | 423 | Too many failed sign-in attempts |
| `RATE_LIMIT_EXCEEDED` | 429 | RPM limit reached |
| `CONCURRENCY_LIMIT_EXCEEDED` | 429 | Too many requests in flight for this user |
| `USAGE_LIMIT_5H_EXCEEDED` | 429 | 5-hour token limit reached |
| `USAGE_LIMIT_WEEKLY_EXCEEDED` | 429 | Weekly token limit reached |
| `UPSTREAM_ERROR` | 502 | 9router failed or returned an error |
| `SYNC_FAILED` | 502 | Model sync could not reach 9router |
| `UPSTREAM_TIMEOUT` | 504 | 9router did not respond in time |
| `INTERNAL_ERROR` | 500 | Unhandled server error |

#### HTTP Status Code Reference

| Status | Used For |
|--------|----------|
| `200 OK` | GET, PUT, PATCH, DELETE that succeed |
| `201 Created` | POST that creates a resource |
| `204 No Content` | DELETE with no response body |
| `400 Bad Request` | Validation error, malformed request |
| `401 Unauthorized` | Token or API key missing, invalid, or expired |
| `403 Forbidden` | Valid credentials, but the role or grant does not allow the action |
| `404 Not Found` | Resource not found |
| `409 Conflict` | Duplicate data or a resource in use |
| `422 Unprocessable` | Business rule error (last admin, key limit, capability missing) |
| `423 Locked` | Account locked after failed sign-ins |
| `429 Too Many Requests` | RPM, concurrency, or usage window limit reached |
| `500 Internal Server Error` | Unhandled error |
| `502 Bad Gateway` | 9router failed |
| `504 Gateway Timeout` | 9router timed out |

#### API Versioning Strategy

- Management endpoints use the prefix `/api/v1/`. The gateway uses `/v1/` (OpenAI-compatible convention)
- **Breaking change** (change a response field, remove an endpoint, change behavior) moves to `/api/v2/`
- **Non-breaking change** (add a field, add an endpoint) stays in `/api/v1/`
- `/api/v1` is not removed when `/api/v2` is released. Both run in parallel for at least **3 months**
- Endpoints being removed send `Deprecation: true` and `Sunset: [date]` headers
- The gateway's `/v1` surface follows the OpenAI API. Changes that break OpenAI compatibility are not allowed

```
BASE URL (console):  https://jagobridge.[team-domain]/api/v1
BASE URL (gateway):  https://jagobridge.[team-domain]/v1     <- set this in client tools
```

---

#### Endpoint Summary: Management API

| Method | Path | Roles | Purpose |
|--------|------|-------|---------|
| POST | `/api/v1/auth/login` | Public | Sign in, get cookies |
| POST | `/api/v1/auth/refresh` | Public (refresh cookie) | Rotate refresh token |
| POST | `/api/v1/auth/logout` | All | Revoke refresh token |
| POST | `/api/v1/auth/change-password` | All | Change own password |
| POST | `/api/v1/auth/accept-invite` | Public (invite token) | Set name and password from invitation |
| GET | `/api/v1/users/me` | All | Own profile, effective access, quota summary |
| GET | `/api/v1/users` | Admin | List users |
| POST | `/api/v1/users/invitations` | Admin | Invite a user |
| POST | `/api/v1/users/invitations/:id/resend` | Admin | Resend invitation |
| DELETE | `/api/v1/users/invitations/:id` | Admin | Revoke invitation |
| GET | `/api/v1/users/:id` | Admin | User detail with effective access |
| PATCH | `/api/v1/users/:id` | Admin | Update profile, status, limit overrides |
| PUT | `/api/v1/users/:id/model-access` | Admin | Set model overrides |
| PUT | `/api/v1/users/:id/feature-access` | Admin | Set feature overrides |
| POST | `/api/v1/users/:id/reset-password` | Admin | Set temporary password |
| DELETE | `/api/v1/users/:id` | Admin | Soft delete and anonymize |
| GET | `/api/v1/access-profiles` | Admin | List profiles |
| POST | `/api/v1/access-profiles` | Admin | Create profile |
| GET | `/api/v1/access-profiles/:id` | Admin | Profile detail |
| PATCH | `/api/v1/access-profiles/:id` | Admin | Update profile limits and flags |
| PUT | `/api/v1/access-profiles/:id/models` | Admin | Set allowed models |
| PUT | `/api/v1/access-profiles/:id/features` | Admin | Set entitled features |
| DELETE | `/api/v1/access-profiles/:id` | Admin | Soft delete (blocked if in use) |
| GET | `/api/v1/models` | Admin | Full catalog with settings |
| GET | `/api/v1/models/available` | All | Models the caller can use |
| POST | `/api/v1/models/sync` | Admin | Sync from 9router |
| PATCH | `/api/v1/models/:id` | Admin | Enable, rename, multiplier, capabilities |
| GET | `/api/v1/features` | Admin | Feature catalog |
| PATCH | `/api/v1/features/:id` | Admin | Enable or disable a feature globally |
| GET | `/api/v1/api-keys` | All (own) / Admin (any user with `?user_id=`) | List keys |
| POST | `/api/v1/api-keys` | All | Create key (full key shown once) |
| DELETE | `/api/v1/api-keys/:id` | All (own) / Admin | Revoke key |
| GET | `/api/v1/usage/summary` | All (own) / Admin (with `?user_id=`) | Quota state for 5-hour and weekly windows |
| GET | `/api/v1/usage/events` | All (own) / Admin | Paginated usage events with filters |
| GET | `/api/v1/usage/stats` | All (own) / Admin | Aggregates for charts |
| GET | `/api/v1/usage/export` | All (own) / Admin | CSV export (F-17) |
| GET | `/api/v1/settings` | Admin | Read settings and connection status |
| PATCH | `/api/v1/settings` | Admin | Update editable settings |
| POST | `/api/v1/settings/test-upstream` | Admin | Test 9router connection |
| GET | `/api/v1/audit-logs` | Admin | Paginated, filterable audit log |
| GET | `/api/v1/chat/sessions` | All | List own playground sessions |
| POST | `/api/v1/chat/sessions` | All | Create session |
| PATCH | `/api/v1/chat/sessions/:id` | All (own) | Rename session |
| DELETE | `/api/v1/chat/sessions/:id` | All (own) | Delete session |
| GET | `/api/v1/chat/sessions/:id/messages` | All (own) | List messages |
| POST | `/api/v1/chat/sessions/:id/messages` | All (own) | Send message (SSE stream) |
| GET | `/health` | Public | Health check (F-13) |

#### Endpoint Summary: AI Gateway (OpenAI-compatible)

| Method | Path | Auth | Purpose |
|--------|------|------|---------|
| GET | `/v1/models` | API key | Models the caller can use |
| POST | `/v1/chat/completions` | API key | Chat completions, streaming or not |

---

#### Endpoint: POST /api/v1/auth/login

**Description:** Sign in with email and password. Sets auth cookies.
**Auth Required:** No (Public)
**Rate limit:** 10 requests per minute per IP, plus account lockout (F-01)

**Request Body:**
```json
{
  "email": "andi@team.example",
  "password": "string"
}
```

**Validation Rules:**
| Field | Type | Required | Rules |
|-------|------|----------|-------|
| email | string | Yes | Email format, max 255 |
| password | string | Yes | Min 1 character |

**Response 200:** Sets `access_token` and `refresh_token` as httpOnly cookies. Response body:
```json
{
  "status": "success",
  "message": "Login successful",
  "data": {
    "user": {
      "id": "550e8400-e29b-41d4-a716-446655440000",
      "name": "Andi",
      "email": "andi@team.example",
      "role": "member",
      "must_change_password": false
    },
    "expires_in": 3600
  }
}
```

**Error Responses:**
| Status | Error Code | Condition |
|--------|-----------|-----------|
| 400 | `VALIDATION_ERROR` | Missing or malformed field |
| 401 | `INVALID_CREDENTIALS` | Wrong email or password (same message for unknown email) |
| 403 | `ACCOUNT_INACTIVE` | Account deactivated by an admin |
| 423 | `ACCOUNT_LOCKED` | Locked after 5 failed attempts |
| 500 | `INTERNAL_ERROR` | Server error |

---

#### Endpoint: POST /api/v1/auth/refresh

**Description:** Rotate the refresh token and issue a new access token. Uses the refresh cookie.
**Auth Required:** No (refresh cookie)

> **Token Rotation:** Each call revokes the old refresh token (`revoked_reason = rotated`) and issues a new one.
> If an already-rotated token is presented again, all of that user's refresh tokens are revoked
> (`revoked_reason = reuse`) and an audit entry is written.

**Error Responses:**
| Status | Error Code | Condition |
|--------|-----------|-----------|
| 401 | `REFRESH_TOKEN_INVALID` | Token not found |
| 401 | `REFRESH_TOKEN_EXPIRED` | Token expired. Sign in again |
| 401 | `REFRESH_TOKEN_REVOKED` | Token already rotated or revoked. Reuse detected |

---

#### Endpoint: POST /api/v1/models/sync

**Description:** Pull the model list from 9router and reconcile it with the catalog.
**Auth Required:** Yes
**Role Access:** `admin`

**Request Body:** None

**Response 200:**
```json
{
  "status": "success",
  "message": "Model sync completed",
  "data": {
    "added": 3,
    "updated": 12,
    "marked_unavailable": 1,
    "duration_ms": 820,
    "synced_at": "2026-10-08T09:00:00Z"
  }
}
```

**Error Responses:**
| Status | Error Code | Condition |
|--------|-----------|-----------|
| 502 | `SYNC_FAILED` | 9router returned an error or was unreachable. Catalog unchanged |
| 403 | `FORBIDDEN` | Caller is not an admin |

---

#### Endpoint: PUT /api/v1/access-profiles/:id/models

**Description:** Replace the list of models a profile allows. Used by the checkbox matrix in the console.
**Auth Required:** Yes
**Role Access:** `admin`

**Request Body:**
```json
{
  "allow_all_models": false,
  "model_ids": ["7b1e...", "a92c..."]
}
```

**Validation Rules:**
| Field | Type | Required | Rules |
|-------|------|----------|-------|
| allow_all_models | boolean | Yes | When true, `model_ids` is ignored |
| model_ids | array of UUID | Yes (may be empty) | Each ID must exist and not be deleted |

**Error Responses:**
| Status | Error Code | Condition |
|--------|-----------|-----------|
| 400 | `VALIDATION_ERROR` | Unknown model ID |
| 404 | `NOT_FOUND` | Profile not found |

---

#### Endpoint: POST /api/v1/api-keys

**Description:** Create an API key for the caller. The full key is returned only in this response.
**Auth Required:** Yes
**Role Access:** `admin`, `member` (own keys only)

**Request Body:**
```json
{
  "name": "laptop-ide",
  "expires_at": null
}
```

**Validation Rules:**
| Field | Type | Required | Rules |
|-------|------|----------|-------|
| name | string | Yes | min 1, max 100 |
| expires_at | string (ISO 8601) or null | No | Max 1 year from now. Null = no expiry |

**Response 201:**
```json
{
  "status": "success",
  "message": "API key created. Copy it now. It will not be shown again.",
  "data": {
    "id": "0c9d...",
    "name": "laptop-ide",
    "key": "jb_a1b2c3d4e5f6...",
    "key_prefix": "jb_a1b2c3d4",
    "expires_at": null,
    "created_at": "2026-10-08T09:10:00Z"
  }
}
```

**Error Responses:**
| Status | Error Code | Condition |
|--------|-----------|-----------|
| 400 | `VALIDATION_ERROR` | Invalid name or expiry |
| 422 | `API_KEY_LIMIT_REACHED` | User already has 10 active keys |

---

#### Endpoint: GET /api/v1/usage/summary

**Description:** Quota state for the caller, or for another user when an admin passes `?user_id=`.
**Auth Required:** Yes
**Role Access:** `admin` (any user), `member` (own only)

**Response 200:**
```json
{
  "status": "success",
  "message": "Usage summary retrieved",
  "data": {
    "user_id": "550e8400-e29b-41d4-a716-446655440000",
    "windows": {
      "five_hour": {
        "used_tokens": 120000,
        "limit_tokens": 500000,
        "remaining_tokens": 380000,
        "reset_at": "2026-10-08T12:40:00Z",
        "state": "ok"
      },
      "weekly": {
        "used_tokens": 1380000,
        "limit_tokens": 2000000,
        "remaining_tokens": 620000,
        "reset_at": "2026-10-13T03:15:00Z",
        "state": "ok"
      }
    },
    "rpm": { "limit": 30 },
    "calculated_at": "2026-10-08T09:10:00Z"
  }
}
```

> `state` is `ok` (below 80%), `warning` (80% to 99%), or `exceeded` (100% or above). For unlimited
> windows, `limit_tokens` and `remaining_tokens` are `-1` and `state` is `unlimited`.

---

#### Endpoint: POST /v1/chat/completions (AI Gateway)

**Description:** OpenAI-compatible chat completion through JagoBridge.
**Auth Required:** Yes (`Authorization: Bearer jb_...`)
**Role Access:** Any active user with a valid key

**Request Body (example):**
```json
{
  "model": "team-coder",
  "messages": [
    { "role": "system", "content": "You are a helpful assistant." },
    { "role": "user", "content": "Explain rolling usage windows." }
  ],
  "stream": false,
  "max_tokens": 1024,
  "temperature": 0.7
}
```

**Response 200 (non-streaming):**
```json
{
  "id": "chatcmpl-9f2a1c",
  "object": "chat.completion",
  "created": 1728384000,
  "model": "team-coder",
  "choices": [
    {
      "index": 0,
      "message": { "role": "assistant", "content": "..." },
      "finish_reason": "stop"
    }
  ],
  "usage": {
    "prompt_tokens": 42,
    "completion_tokens": 230,
    "total_tokens": 272
  }
}
```

**Response 200 (streaming):** `Content-Type: text/event-stream`, OpenAI chunk format, ends with `data: [DONE]`.
If the client requested usage, the final chunk contains `usage`.

**Rejection examples:**

```http
HTTP/1.1 429 Too Many Requests
Retry-After: 1812
X-Usage-5h-Remaining: 0
X-Usage-Weekly-Remaining: 620000

{
  "error": {
    "message": "Usage limit reached for the last 5 hours. Try again in 1812 seconds.",
    "type": "rate_limit_error",
    "code": "USAGE_LIMIT_5H_EXCEEDED",
    "param": null
  }
}
```

**Error Responses:**
| Status | Error Code | Condition |
|--------|-----------|-----------|
| 400 | `VALIDATION_ERROR` | Missing `model` or `messages`, malformed body |
| 401 | `INVALID_API_KEY` | Key missing, unknown, revoked, or expired |
| 403 | `USER_INACTIVE` | User deactivated |
| 403 | `MODEL_NOT_ALLOWED` | User cannot use the model |
| 403 | `FEATURE_NOT_ENTITLED` | User cannot use a requested feature |
| 404 | `MODEL_NOT_FOUND` | Model unknown, disabled, or unavailable |
| 422 | `MODEL_CAPABILITY_NOT_SUPPORTED` | Model cannot do the requested feature |
| 429 | `RATE_LIMIT_EXCEEDED` | RPM limit reached |
| 429 | `CONCURRENCY_LIMIT_EXCEEDED` | Too many requests in flight |
| 429 | `USAGE_LIMIT_5H_EXCEEDED` | 5-hour limit reached |
| 429 | `USAGE_LIMIT_WEEKLY_EXCEEDED` | Weekly limit reached |
| 502 | `UPSTREAM_ERROR` | 9router failed |
| 504 | `UPSTREAM_TIMEOUT` | 9router timed out |

---

#### Endpoint: GET /v1/models (AI Gateway)

**Description:** Lists models the caller can use. Only enabled, available models that pass the access rule are listed.
**Auth Required:** Yes (API key)

**Response 200:**
```json
{
  "object": "list",
  "data": [
    {
      "id": "team-coder",
      "object": "model",
      "created": 1728300000,
      "owned_by": "9router"
    }
  ]
}
```

---

#### Endpoint: GET /health

**Description:** Health check for operators and uptime monitoring. No authentication.

```json
{
  "status": "healthy",
  "version": "1.0.0",
  "timestamp": "2026-10-08T09:00:00Z",
  "services": {
    "database": "healthy",
    "redis": "healthy",
    "upstream_9router": "healthy"
  }
}
```

Possible `status` values: `healthy`, `degraded` (upstream down, HTTP 200), `unhealthy` (database or Redis down, HTTP 503).

---

### 6.5 Project Structure

```
jagobridge/
├── frontend/                              # React + TypeScript (Vite) web console
│   ├── src/
│   │   ├── app/
│   │   │   ├── App.tsx                    # Root component
│   │   │   ├── routes.tsx                 # Route table with role guards
│   │   │   └── providers.tsx              # TanStack Query, auth context, toasts, Sentry
│   │   ├── pages/                         # One folder per screen (Section 11.1)
│   │   │   ├── auth/                      # LoginPage, AcceptInvitePage, ChangePasswordPage
│   │   │   ├── dashboard/
│   │   │   ├── models/
│   │   │   ├── users/                     # UsersPage, UserDetailPage
│   │   │   ├── access-profiles/
│   │   │   ├── features/
│   │   │   ├── usage/
│   │   │   ├── api-keys/
│   │   │   ├── playground/
│   │   │   ├── audit-logs/
│   │   │   ├── settings/
│   │   │   └── profile/
│   │   ├── components/
│   │   │   ├── ui/                        # shadcn/ui primitives
│   │   │   ├── layout/                    # Sidebar, header, banners
│   │   │   ├── charts/                    # Gauges, usage charts
│   │   │   └── features/                  # Domain components (e.g., AccessMatrix)
│   │   ├── hooks/                         # TanStack Query hooks per resource
│   │   ├── lib/
│   │   │   ├── api-client.ts              # Typed client, error mapping, one refresh retry
│   │   │   ├── format.ts                  # Dates, numbers, token formatting
│   │   │   └── permissions.ts             # Role checks for UI (server remains the authority)
│   │   ├── types/                         # Shared API types (mirrors Section 6.4)
│   │   ├── styles/                        # Tailwind entry and theme tokens (Section 11.2)
│   │   └── main.tsx                       # Entry point
│   ├── tests/                             # Vitest unit tests and Playwright E2E
│   ├── index.html
│   ├── package.json
│   ├── tsconfig.json
│   └── vite.config.ts
│
├── backend/                               # Node.js + Express + TypeScript
│   ├── src/
│   │   ├── api/v1/                        # Management API (/api/v1)
│   │   │   ├── auth.routes.ts
│   │   │   ├── users.routes.ts
│   │   │   ├── access-profiles.routes.ts
│   │   │   ├── models.routes.ts
│   │   │   ├── features.routes.ts
│   │   │   ├── api-keys.routes.ts
│   │   │   ├── usage.routes.ts
│   │   │   ├── settings.routes.ts
│   │   │   ├── audit-logs.routes.ts
│   │   │   └── chat.routes.ts
│   │   ├── gateway/                       # AI Gateway (/v1)
│   │   │   ├── gateway.routes.ts          # /v1/models, /v1/chat/completions
│   │   │   ├── pipeline.ts                # Single source of truth for request checks and recording
│   │   │   ├── upstream-client.ts         # fetch client to 9router, timeouts, retry, streaming
│   │   │   ├── openai-errors.ts           # OpenAI-format error builder
│   │   │   └── headers.ts                 # Usage and rate limit headers
│   │   ├── middleware/
│   │   │   ├── auth.ts                    # requireAuth, requireRole
│   │   │   ├── api-key.ts                 # Gateway API key authentication
│   │   │   ├── rate-limit.ts              # Per-IP limits for login and management API
│   │   │   ├── request-id.ts
│   │   │   └── error-handler.ts           # Global error handler
│   │   ├── core/
│   │   │   ├── config.ts                  # Settings from .env, validated with Zod at startup
│   │   │   ├── security.ts                # JWT, bcrypt, token rotation, API key hashing
│   │   │   ├── errors.ts                  # AppError and GatewayError classes
│   │   │   └── logger.ts                  # pino JSON logger, PII masking
│   │   ├── db/
│   │   │   ├── knex.ts                    # Knex instance and connection pool
│   │   │   ├── migrations/                # Knex migration files (up and down)
│   │   │   └── seeds/                     # Features and default profiles
│   │   ├── repositories/                  # Knex queries (no queries in routes)
│   │   ├── services/
│   │   │   ├── access.service.ts          # Effective access rules (models, features)
│   │   │   ├── usage.service.ts           # Rolling windows, reset time calculation
│   │   │   ├── rate-limit.service.ts      # RPM and concurrency (Redis)
│   │   │   ├── model-sync.service.ts      # 9router catalog sync
│   │   │   ├── invitation.service.ts
│   │   │   ├── audit.service.ts
│   │   │   └── chat.service.ts            # Playground sessions and messages
│   │   ├── schemas/                       # Zod request and response schemas
│   │   ├── jobs/
│   │   │   ├── scheduler.ts               # Model sync schedule
│   │   │   └── retention.ts               # Usage, audit, playground purge
│   │   ├── cli/
│   │   │   ├── index.ts                   # CLI entry point
│   │   │   └── create-admin.ts            # First admin setup command
│   │   ├── app.ts                         # Express app setup
│   │   └── server.ts                      # Server entry point
│   ├── tests/
│   │   ├── unit/
│   │   ├── integration/
│   │   └── load/                          # k6 scripts
│   ├── knexfile.ts
│   ├── package.json
│   ├── tsconfig.json
│   └── .env.example                       # Template env vars (never commit .env)
│
├── deploy/
│   ├── docker-compose.yml
│   ├── nginx/jagobridge.conf
│   └── backup/
│
├── docs/
│   ├── PRD.md
│   ├── API.md
│   └── ARCHITECTURE.md
│
├── .github/workflows/
│   ├── test.yml
│   └── deploy.yml
│
└── README.md
```

#### Environment Variables (.env.example)

```bash
# ================================================================
# APPLICATION
# ================================================================
APP_NAME=jagobridge
APP_ENV=development                    # development | staging | production
APP_DEBUG=true                         # false in staging and production
APP_SECRET_KEY=your-secret-key-here    # min 32 chars, random, never share
FRONTEND_BASE_URL=http://localhost:3000
CORS_ALLOWED_ORIGINS=http://localhost:3000
DEFAULT_TIMEZONE=Asia/Jakarta

# ================================================================
# DATABASE
# ================================================================
DATABASE_URL=postgresql://user:password@localhost:5432/jagobridge

# ================================================================
# REDIS
# ================================================================
REDIS_URL=redis://localhost:6379/0

# ================================================================
# JWT / AUTH
# ================================================================
JWT_SECRET_KEY=your-jwt-secret-here    # MUST differ from APP_SECRET_KEY
JWT_ALGORITHM=HS256
JWT_ACCESS_TOKEN_EXPIRE_MINUTES=60     # 1 hour
JWT_REFRESH_TOKEN_EXPIRE_DAYS=7        # 7 days
LOGIN_MAX_FAILED_ATTEMPTS=5
LOGIN_LOCK_MINUTES=15
INVITATION_EXPIRE_HOURS=72

# ================================================================
# UPSTREAM: 9ROUTER
# ================================================================
UPSTREAM_BASE_URL=https://9router.jagoai.dev/v1
UPSTREAM_API_KEY=                      # team key, server-side only
UPSTREAM_CONNECT_TIMEOUT_SECONDS=5
UPSTREAM_FIRST_BYTE_TIMEOUT_SECONDS=60
UPSTREAM_STREAM_IDLE_TIMEOUT_SECONDS=60
MODEL_SYNC_INTERVAL_MINUTES=60

# ================================================================
# GATEWAY SAFETY
# ================================================================
GATEWAY_ENABLED=true                   # emergency switch (Section 6.3 rollback)
MAX_INFLIGHT_REQUESTS_PER_USER=5
USAGE_RETENTION_DAYS=180
AUDIT_RETENTION_DAYS=365
PLAYGROUND_RETENTION_DAYS=90
PLAYGROUND_UPLOAD_DIR=/data/uploads
PLAYGROUND_MAX_UPLOAD_MB=5

# ================================================================
# EMAIL (SMTP)
# ================================================================
SMTP_HOST=
SMTP_PORT=587
SMTP_USER=
SMTP_PASSWORD=
SMTP_FROM=JagoBridge <no-reply@team.example>

# ================================================================
# MONITORING
# ================================================================
SENTRY_DSN=
LOG_LEVEL=INFO                         # DEBUG only in development
```

### 6.6 Third-Party Integrations

| Service | Purpose | SDK / Library | Environments | Notes |
|---------|---------|---------------|--------------|-------|
| **9router** (`https://9router.jagoai.dev/v1`) | Upstream LLM access (model list, chat completions) | Node.js fetch (undici), OpenAI-compatible REST | Staging + Production | Team upstream key. Confirm OpenAI compatibility (A-01) and usage reporting (A-03) |
| SMTP provider | Invitations, lockout notices, admin notices | Nodemailer | Staging + Production | Provider to be chosen (Q-11) |
| Sentry | Error monitoring (backend and frontend) | @sentry/node, @sentry/react | All | DSN in environment variables |
| Uptime monitor | Availability checks on `/health` | External service | Production | Alerts when down more than 1 minute |

> **Removed from template:** Firebase (Auth, FCM, Crashlytics), Midtrans, WhatsApp Business, and OpenAI API are not
> used. JagoBridge's model provider is 9router only.

---

## 7. Coding Standards

> **Note for AI:** All generated code MUST follow the rules in this section.

### 7.1 General Principles

- **Clean Architecture:** Separate presentation, domain, and data. Do not bypass layers.
- **Single Responsibility:** One class or function, one responsibility.
- **DRY:** Extract any logic used more than twice.
- **KISS:** Do not over-engineer before a real need exists.
- **Fail Fast:** Validate input at the edge. Invalid data never reaches business logic.
- **No Magic Numbers:** Every constant has a name (for example `FIVE_HOUR_WINDOW_SECONDS = 5 * 60 * 60`).
- **Single Gateway Pipeline:** Access, feature, and limit checks exist only in `gateway/pipeline.ts`. Any new route that calls a model must call that pipeline.
- **Priority Rule:** Do not start P1 features before all P0 features are built and tested.
- **File Structure Rule:** Do not create files outside the structure in Section 6.5.

### 7.2 Backend Standards (Node.js / Express / TypeScript)

```ts
// Naming conventions
camelCase         // variables, functions, parameters
PascalCase        // classes, types, interfaces
SCREAMING_SNAKE   // constants
kebab-case        // file names (access.service.ts) and URL paths (/access-profiles)

// Rules
// - TypeScript strict mode. No `any`. Use `unknown` and narrow it with Zod
// - Every exported function has an explicit return type
// - Never return raw database rows. Map them to a response schema first
// - Never query the database in a route handler. Routes call services; services call repositories
// - Soft delete: set deleted_at = now(). Never DELETE from mutable business tables
// - All config comes from .env, validated once at startup with Zod. Never read process.env elsewhere
// - Throw AppError (or GatewayError for /v1). Never throw a plain Error for an expected failure
// - Never log prompt content, completion content, tokens, passwords, or keys (Section 9.3)
// - The upstream API key is read only in gateway/upstream-client.ts
// - Timestamps are stored in UTC
// - Async errors reach the global error handler. No unhandled promise rejections
```

### 7.3 Frontend Standards (React / TypeScript)

```ts
// Naming conventions
camelCase         // variables, functions, parameters, hooks (useUsageSummary)
PascalCase        // component files and names (UsageGauge.tsx), types, interfaces
kebab-case        // non-component file names (api-client.ts)
SCREAMING_SNAKE   // constants

// Rules
// - TypeScript strict mode. No `any`
// - Components do not call fetch directly. Use a hook in hooks/ that calls lib/api-client.ts
// - Business rules are not duplicated in components. UI permission checks are for display only;
//   the server is the authority
// - Every data view has loading, empty, and error states
// - Never store tokens in localStorage or sessionStorage (httpOnly cookies only)
// - Never display a full API key after creation. Show it once with a copy button
// - All user-visible strings come from a strings file (ready for future translation)
// - Keep components under about 150 lines. Extract when a component mixes data and layout
// - Route guards check the role and redirect to /login or /change-password
```

### 7.4 API Response Format Standard

```ts
// Use these helpers in all management endpoints. Do not return raw objects
import { successResponse, paginatedResponse } from "../schemas/response";

// Single resource
res.status(200).json(successResponse(profileDto, "Access profile retrieved"));

// Paginated list
res.status(200).json(paginatedResponse(users, { total, page, limit }));

// Errors: throw AppError, handled by the global error handler
throw new AppError(409, "PROFILE_IN_USE",
  "Profile is assigned to users and cannot be deleted",
  { user_count: [String(count)] });
```

```ts
// Gateway (/v1/*) errors use the OpenAI-compatible format
import { GatewayError } from "../core/errors";

throw new GatewayError(429, "USAGE_LIMIT_5H_EXCEEDED", "rate_limit_error",
  "Usage limit reached for the last 5 hours.", { retryAfterSeconds: 1812 });
```

### 7.5 Git Workflow

```
Branch naming:
  main                        # production: protected, merge by PR only
  develop                     # staging: integration branch
  feature/[F-ID]-[desc]       # feature/F-08-usage-windows
  fix/[desc]                  # fix/rolling-window-off-by-one
  hotfix/[desc]               # urgent fix for production

Commit messages (Conventional Commits):
  feat(gateway): enforce 5-hour usage window
  fix(auth): revoke all sessions on refresh token reuse
  chore(deps): update next to 14.2.x
  refactor(access): extract effective access rule to service
  test(usage): add rolling window reset time tests
  docs(api): document model sync response

Pull request:
  - Short description of what changed and why
  - Link to the story or feature ID (e.g., F-08, US-12)
  - At least 1 approval before merge
  - All CI checks must be green
  - Squash merge to develop, regular merge to main
```

### 7.6 Linting & Formatting Tools

| Tool | Purpose | Config |
|------|---------|--------|
| ESLint (typescript-eslint; react and react-hooks plugins on frontend) | Linting | `eslint.config.js` |
| Prettier | Formatting | `.prettierrc` |
| `tsc --noEmit` | Type checking | `tsconfig.json` |
| Vitest | Unit and integration tests | `vitest.config.ts` |
| Husky + lint-staged | Runs lint and format on staged files before each commit | `package.json` |

```json
// backend/package.json (scripts)
{
  "scripts": {
    "dev": "tsx watch src/server.ts",
    "build": "tsc -p tsconfig.json",
    "lint": "eslint src tests",
    "format:check": "prettier --check src tests",
    "typecheck": "tsc --noEmit",
    "test": "vitest run",
    "cli": "tsx src/cli/index.ts",
    "migrate:latest": "knex migrate:latest",
    "migrate:rollback": "knex migrate:rollback",
    "migrate:status": "knex migrate:status"
  },
  "lint-staged": {
    "*.ts": ["eslint --fix", "prettier --write"]
  }
}
```

Run before every commit (also enforced by the Husky hook):
```bash
npm run lint
npm run format:check
npm run typecheck
npm test
```

The frontend uses the same tools with its own `package.json` scripts and the React ESLint plugins.

---

## 8. Testing Strategy

### 8.1 Testing Pyramid

```
         /\
        /E2E\          <- Few and slow: critical flows only (sign-in, grant model, call gateway)
       /------\
      /  Integ \       <- Medium: API endpoints + DB + Redis + mocked 9router
     /----------\
    /  Unit      \     <- Many and fast: access rules, usage windows, validators, services
   /--------------\
```

### 8.2 Unit Testing

**What is tested:** Access rules, usage window math, reset-time calculation, feature detection, token multiplier,
password and token rules, validators, and utility functions.

```ts
// backend/tests/unit/access.service.test.ts
import { describe, it, expect } from "vitest";
import { canUseModel } from "../../src/services/access.service";
import { makeModel, makeProfile, makeUser } from "../factories";

describe("canUseModel", () => {
  it("denies when a user override denies a model the profile allows", () => {
    const model = makeModel();
    const profile = makeProfile({ allowAllModels: false, modelIds: [model.id] });
    const user = makeUser({ profile, overrides: { [model.id]: "deny" } });
    expect(canUseModel(user, model)).toBe(false);
  });

  it("denies a disabled model even when allow-all is set", () => {
    const model = makeModel({ isEnabled: false });
    const user = makeUser({ profile: makeProfile({ allowAllModels: true }) });
    expect(canUseModel(user, model)).toBe(false);
  });
});
```

```ts
// backend/tests/unit/usage.service.test.ts
import { describe, it, expect } from "vitest";
import { weighTokens, fiveHourResetAt } from "../../src/services/usage.service";

const HOUR_MS = 60 * 60 * 1000;

describe("usage calculations", () => {
  it("applies the token multiplier", () => {
    expect(weighTokens({ prompt: 1000, completion: 500, multiplier: 2.0 })).toBe(3000);
  });

  it("returns the time when the oldest event leaves the window", () => {
    const now = new Date("2026-10-08T09:00:00Z");
    const events = [
      { at: new Date(now.getTime() - 4.5 * HOUR_MS), tokens: 300_000 },
      { at: new Date(now.getTime() - 1 * HOUR_MS), tokens: 250_000 },
    ];
    const reset = fiveHourResetAt(events, { limit: 500_000, now });
    expect(reset).toEqual(new Date(now.getTime() - 4.5 * HOUR_MS + 5 * HOUR_MS));
  });
});
```

**Frontend unit example (Vitest + Testing Library):**
```tsx
// frontend/tests/components/UsageGauge.test.tsx
it("shows the warning state at 80 percent", () => {
  render(<UsageGauge used={400_000} limit={500_000} label="5-hour" />);
  expect(screen.getByRole("meter")).toHaveAttribute("data-state", "warning");
});
```

### 8.3 Integration Testing

**What is tested:** Each management endpoint end to end with a real PostgreSQL and Redis (test containers). The
gateway is tested with a mocked 9router (MSW, Mock Service Worker), so no real upstream calls are made in CI.

**Required gateway test cases (all must pass before release):**

| # | Test | Expected |
|---|------|----------|
| GW-01 | Valid key, allowed model, non-streaming | 200, usage recorded, weighted tokens correct |
| GW-02 | Valid key, allowed model, streaming | SSE chunks forwarded, usage recorded from final chunk |
| GW-03 | Streaming without usage from upstream | Estimate used, `usage_estimated = true` |
| GW-04 | Revoked, expired, or unknown key | 401 `INVALID_API_KEY`, nothing forwarded |
| GW-05 | Deactivated user with active key | 403 `USER_INACTIVE` |
| GW-06 | Model not allowed by profile | 403 `MODEL_NOT_ALLOWED` |
| GW-07 | Model allowed but user denied | 403 `MODEL_NOT_ALLOWED` |
| GW-08 | Feature not entitled (`tools` present) | 403 `FEATURE_NOT_ENTITLED` |
| GW-09 | Model lacks capability (image input) | 422 `MODEL_CAPABILITY_NOT_SUPPORTED` |
| GW-10 | RPM exceeded | 429 `RATE_LIMIT_EXCEEDED` with `Retry-After` |
| GW-11 | 5-hour limit exceeded | 429 `USAGE_LIMIT_5H_EXCEEDED`, upstream not called |
| GW-12 | Weekly limit exceeded, 5-hour OK | 429 `USAGE_LIMIT_WEEKLY_EXCEEDED` |
| GW-13 | Window recovers after old events expire | Next request admitted |
| GW-14 | `max_tokens` above profile cap | Lowered to cap, change logged |
| GW-15 | Upstream connection refused | One retry, then 502, usage row with 0 tokens |
| GW-16 | Upstream timeout before first byte | 504 `UPSTREAM_TIMEOUT` |
| GW-17 | Client disconnects mid-stream | Upstream cancelled, usage `client_cancelled` |
| GW-18 | Client API key never reaches upstream | Upstream request has only the team key (asserted in mock) |
| GW-19 | Unlimited profile (limit 0) | Headers show `-1`, no admission block |
| GW-20 | Concurrency: 10 parallel requests from one user | At most 5 admitted in flight |

**Other required integration tests:**
- Login lockout after 5 failures, and reset after 15 minutes
- Refresh token rotation, and reuse detection revoking all sessions
- Invitation accept, expired invitation, and resend revoking the old token
- Profile delete blocked while in use (`PROFILE_IN_USE`)
- Last admin protection (`LAST_ADMIN`)
- Model sync: new models disabled, missing models unavailable, failure keeps catalog

### 8.4 UI and End-to-End Testing

- **Component tests:** Vitest and Testing Library for gauges, access matrix, key creation dialog, and banners
- **E2E tests:** Playwright for: (1) admin signs in, syncs models, grants a model to a profile; (2) member signs in,
  creates an API key, calls the gateway from the playground; (3) admin sets a user's weekly limit and the member sees the new gauge; (4) invitation accept flow
- E2E runs on staging before each production deployment

### 8.5 Coverage Targets

| Layer | Minimum Coverage | Tool |
|-------|-----------------|------|
| Backend unit | 70% | Vitest coverage (v8) |
| Backend integration | All P0 endpoints and GW-01 to GW-20 | Vitest + Supertest |
| Frontend unit | 60% | Vitest coverage |
| Frontend E2E | Four critical flows in 8.4 | Playwright |

### 8.6 Testing Tools

| Tool | Platform | Purpose |
|------|----------|---------|
| Vitest | Node.js and React | Unit and integration tests |
| @vitest/coverage-v8 | Node.js and React | Coverage reports |
| Supertest | Node.js | HTTP-level integration tests against the Express app |
| testcontainers (Node) | Node.js | Real PostgreSQL and Redis in tests |
| MSW (Mock Service Worker) | Node.js and React | Mock 9router HTTP calls and streams, and mock API in component tests |
| @faker-js/faker | Node.js and React | Test data factories |
| Testing Library | React | Component and hook tests |
| Playwright | TypeScript | End-to-end tests |

### 8.7 Load, Performance, and Accuracy Testing

**Goal:** Confirm the targets in Section 2.5, and confirm usage accounting is accurate, before production deployment.

**Tools:**

| Tool | Purpose | Install |
|------|---------|---------|
| `k6` | Load testing with scripted user flows in JavaScript (primary) | `brew install k6` or Docker image |

**Required scenarios (run on staging, using a mock upstream for the load and the real upstream for a small smoke run):**

| Scenario | Concurrent Users | Duration | Expected |
|----------|-----------------|----------|----------|
| Baseline gateway load | 30 active users | 10 min | Gateway overhead p95 < 100 ms, error rate < 0.5% |
| Spike | 3x baseline, sudden | 5 min | System recovers within 60 seconds |
| Endurance | 30 active users | 30 min | No memory growth, stable latency |
| Limit race | 20 users, each sending bursts of 10 | 5 min | No user exceeds the limit by more than the in-flight allowance |
| Streaming | 50 concurrent streams | 10 min | First-token overhead p95 < 50 ms |

**Usage reconciliation (before release):** For a sample of 1,000 non-estimated requests on staging, compare
`usage_events.prompt_tokens + completion_tokens` with the values reported by the mock upstream. Target: 100% match.

**Run command (k6):**
```bash
k6 run \
  --env BASE_URL=https://staging.jagobridge.team.example \
  --env API_KEY=$LOAD_TEST_KEY \
  --vus 30 \
  --duration 10m \
  tests/load/gateway.k6.js
```

**When to run:**
- Before every production release
- After any change to the usage query, the pipeline, or the rate limit logic
- After adding a database index (verify improvement)

---

## 9. Logging, Monitoring & Error Handling

### 9.1 Log Levels

| Level | When | Example |
|-------|------|---------|
| `DEBUG` | Development only. Never in production | Raw SQL, internal state |
| `INFO` | Normal important events | Sign-in success, gateway request completed, model sync completed |
| `WARNING` | Not ideal but not an error | Upstream retry, max_tokens lowered, estimated usage used |
| `ERROR` | Handled error, service still running | Upstream returned 5xx, model sync failed, email not sent |
| `CRITICAL` | Fatal error | Database connection lost, Redis unavailable for more than 1 minute |

> pino level mapping: DEBUG = `debug`, INFO = `info`, WARNING = `warn`, ERROR = `error`, CRITICAL = `fatal`.

### 9.2 Log Format (Structured JSON)

```json
{
  "timestamp": "2026-10-08T09:10:00.123Z",
  "level": "INFO",
  "service": "gateway",
  "request_id": "req_9f2a1c",
  "user_id": "550e8400-e29b-41d4-a716-446655440000",
  "api_key_prefix": "jb_a1b2c3d4",
  "model": "team-coder",
  "method": "POST",
  "path": "/v1/chat/completions",
  "status_code": 200,
  "error_code": null,
  "duration_ms": 1480,
  "upstream_ms": 1450,
  "gateway_overhead_ms": 30,
  "weighted_tokens": 272,
  "message": "Chat completion completed",
  "extra": {}
}
```

### 9.3 What Must and Must Not Be Logged

**Must be logged:**
- Every incoming request: method, path, status, duration, request ID
- Every gateway request: user ID, API key prefix, model public name, status, error code, weighted tokens, and the split between upstream time and gateway overhead
- Every error with full stack trace
- Critical actions: sign-in, sign-out, lockout, refresh-token reuse, user and profile changes, model sync, settings changes, key creation and revocation
- Upstream calls: status, duration, retry count

**Must NOT be logged (sensitive data):**
- Passwords in any form, including temporary passwords
- Access tokens, refresh tokens, invitation tokens, and API keys (only the 8-character prefix)
- Upstream API key
- Prompt content, message content, image data, and model output
- Full request bodies. If a body must be logged for debugging in development, mask `messages`, `password`, and `api_key` fields first
- Email addresses in plain text in logs for member activity (use user ID)

### 9.4 Error Handling Pattern

```ts
// backend/src/core/errors.ts
export class AppError extends Error {
  constructor(
    public readonly statusCode: number,
    public readonly errorCode: string,
    message: string,
    public readonly errors: Record<string, string[]> = {},
  ) {
    super(message);
  }
}

// backend/src/middleware/error-handler.ts
// Gateway routes (/v1/*) use GatewayError and the OpenAI error shape (Section 6.4).
// This handler covers the management API (/api/v1/*) and unexpected errors.
export function errorHandler(err: unknown, req: Request, res: Response, _next: NextFunction): void {
  if (err instanceof AppError) {
    logger.error({ errorCode: err.errorCode, requestId: req.id }, err.message);
    res.status(err.statusCode).json({
      status: "error",
      message: err.message,
      error_code: err.errorCode,
      errors: err.errors,
    });
    return;
  }
  logger.fatal({ err, requestId: req.id }, "unhandled_exception");
  res.status(500).json({
    status: "error",
    message: "Internal server error",
    error_code: "INTERNAL_ERROR",
  });
}
```

**Upstream error mapping (gateway):**
- Connection refused or DNS failure: one retry, then `502 UPSTREAM_ERROR`
- Timeout before first byte or idle timeout: `504 UPSTREAM_TIMEOUT`
- Upstream 4xx: pass the status and message through in OpenAI format (for example, invalid parameters from the upstream)
- Upstream 5xx: `502 UPSTREAM_ERROR`, with the upstream request ID logged

### 9.5 Monitoring & Alerting

| Tool | Purpose | Alert Trigger |
|------|---------|---------------|
| Sentry | Backend and frontend error tracking | New error type, or error rate above 1% |
| Uptime monitor | `/health` every minute | Down for more than 1 minute |
| Structured logs + dashboard | Gateway latency, overhead, error rate by model | Gateway overhead p95 above 100 ms for 10 minutes; upstream error rate above 5% for 5 minutes |
| Job monitor | Model sync and retention job runs | Sync failed twice in a row; retention job failed |
| Disk monitor | Upload directory and database disk | Disk above 80% |

**Health check:** See Section 6.4 (`GET /health`).

---

## 10. Data Privacy & Compliance

> JagoBridge stores personal data of team members (name, email) and usage metadata. The Indonesian Personal Data
> Protection Law (UU PDP, Law No. 27 of 2022, in full effect since October 2024) applies to personal data
> processing. A short legal review is recommended before production (Q-07, Q-10).
>
> **Important:** Prompts and responses are sent to 9router to produce answers. JagoBridge does not store
> prompt or response content for API traffic. Playground history is stored, and it is user-controlled.

### 10.1 Data Inventory

| Data Collected | Purpose | Stored In | Retention | Sensitive? |
|----------------|---------|-----------|-----------|------------|
| Name, email | Account identification | PostgreSQL | Active account + 1 year after deactivation | No |
| Password (bcrypt hash) | Authentication | PostgreSQL | Active account only | Yes |
| API key hash and prefix | Gateway authentication | PostgreSQL | Until revoked + 30 days | Yes (hash) |
| Refresh tokens (hash) | Session management | PostgreSQL | Until expiry or revocation + 30 days | Yes (hash) |
| Usage events (metadata: model, tokens, timestamps, status) | Limits, reports, audit | PostgreSQL | 180 days (Q-07) | No |
| Audit log entries | Accountability | PostgreSQL | 365 days (Q-07) | No |
| Playground messages and images | Chat history for the user | PostgreSQL and server disk | 90 days or until the user deletes them (Q-07) | Yes |
| Client IP address and user agent | Security and audit | Audit log and access log | 90 days | No |
| Application logs | Debugging and monitoring | Logging service | 30 days | No |

### 10.2 User Rights (UU PDP)

| Right | Implementation |
|-------|----------------|
| **Right of access** (see what data is held) | `GET /api/v1/users/me` shows profile and quota. Admin export on request |
| **Right of correction** | Users edit their name in the profile. Email change is requested to an admin |
| **Right of erasure** | Admin deletes the user: soft delete, API keys revoked, name and email anonymized, usage kept with an anonymized reference |
| **Right of portability** | `GET /api/v1/usage/export` (own usage as CSV). Playground sessions can be downloaded as JSON |
| **Right to object** | Playground history can be turned off per user in settings |

### 10.3 Data Security Checklist

- [ ] Passwords hashed with bcrypt (cost factor 12)
- [ ] All traffic over HTTPS only (Nginx, TLS 1.2 or higher)
- [ ] API keys stored as SHA-256 hashes only
- [ ] Upstream key stored in environment variables, never in the database or the UI
- [ ] Data at rest encrypted at the disk level (server provider feature or LUKS)
- [ ] PII never appears in logs (Section 9.3)
- [ ] Access to production data limited to named admins; database access through SSH tunnel only
- [ ] Daily encrypted backups of PostgreSQL, with a monthly restore test
- [ ] Breach response plan written, with named contacts (Section 14, R-08)
- [ ] Playground upload directory is not web-accessible; images are served only through an authorized endpoint

### 10.4 Internal Usage Notice

- [ ] A usage notice is shown at first sign-in and must be acknowledged. It explains what is recorded (usage metadata, playground history), retention, and that prompts are processed by 9router
- [ ] The notice text is reviewed by the Product Owner and, if available, legal before release
- [ ] There is no public Privacy Policy or Terms of Service, because the app is internal. The usage notice replaces them. If the app is ever opened to external users, this section is reopened

---

## 11. UI/UX Requirements

### 11.1 Screen List

| ID | Screen | Persona | Priority | Notes |
|----|--------|---------|----------|-------|
| S-01 | Login | All | P0 | Email and password. Lockout message |
| S-02 | Accept Invitation | New member | P0 | Name and password, then usage notice |
| S-03 | Change Password | All | P0 | Forced on first sign-in or after admin reset |
| S-04 | Dashboard | All | P0 | Member: own gauges and recent activity. Admin: team summary |
| S-05 | Models | All | P0 | Member: models they can use. Admin: full catalog, sync button, edit drawer |
| S-06 | Users | Admin | P0 | List, search, filters, invite |
| S-07 | User Detail | Admin | P0 | Profile, status, limit overrides, model and feature overrides, keys, usage |
| S-08 | Access Profiles | Admin | P0 | List and editor: limits, allow-all, model matrix, feature checklist |
| S-09 | Features | Admin | P0 | Catalog with global toggle |
| S-10 | Usage | All | P0 | Member: own. Admin: team with filters, top users, top models |
| S-11 | API Keys | All | P0 | List, create (shown once), revoke |
| S-12 | Playground | All | P1 | Sessions, model picker, streaming chat, image upload when entitled |
| S-13 | Audit Log | Admin | P1 | Filterable table |
| S-14 | Settings | Admin | P0 | Timezone, sync interval, retention, concurrency, connection test |
| S-15 | Profile | All | P0 | Own name, password change, sign out |
| S-16 | Usage Notice | All | P0 | Shown at first sign-in, must be acknowledged |

### 11.2 Design References

- **Design Tool:** Figma (to be set up by the Designer)
- **Design Link:** `[URL to Figma file]`
- **Design System:** shadcn/ui on Tailwind CSS. Light theme for release 1. Dark theme is P2. Colors are defined as Tailwind theme tokens
- **Visual direction:** Clean and white-first layout. Light gray for structure, blue for actions. The same palette is used in admin and member views
- **Primary (blue):** `#2563EB`. Buttons, links, active navigation, and focus rings (shade proposed, pending Designer confirmation)
- **Clean white (background):** `#FFFFFF`. Main page background
- **Light gray (surfaces):** `#F3F4F6`. Sidebar, cards, table headers, and input backgrounds
- **Border:** `#E5E7EB`
- **Text:** `#111827` (primary), `#6B7280` (secondary)
- **Success:** `#16A34A` (proposed). Used for healthy gauges and active states
- **Warning:** `#D97706` (proposed). Used for quota at 80% and above
- **Error:** `#DC2626` (proposed). Used for quota at 100%, errors, and destructive actions

### 11.3 User Flows

**Admin: grant a new model to the team**
```
Admin opens Models
  +-- Clicks "Sync now"
  |     +-- New model appears (disabled) -> Admin opens edit drawer
  |           +-- Sets public name, multiplier, capability checks -> Enables model
  +-- Opens Access Profiles -> "Member" -> Model matrix -> ticks the new model -> Save
        +-- Success toast. Users see the model within 60 seconds
```

**Member: call a model from an IDE**
```
Member opens API Keys
  +-- Creates key "laptop-ide" -> copies the key (shown once)
  +-- Opens Models -> copies the public name and base URL
  +-- Configures IDE: base URL https://jagobridge.team.example/v1, key jb_...
        +-- Requests succeed -> Dashboard shows the gauge moving
        +-- Request rejected (429) -> IDE shows the message with reset time
```

**Member: quota reached in the playground**
```
Member sends a message
  +-- Limit exceeded -> Message not sent
        +-- Inline message: "Weekly limit reached. Resets Monday 00:00 (WIB)"
        +-- Red banner stays on every page until the reset time
```

### 11.4 UI States and Behavior Rules

- Every list, chart, and form has **loading** (skeleton), **empty** (what to do next), and **error** (what went wrong and a retry button) states
- Quota gauges: green below 80%, amber from 80% to 99%, red at 100% or above. Always show the number, not only the color
- Times are shown in the default timezone (F-12), with the timezone label
- Destructive actions (revoke key, deactivate user, delete profile) need a confirmation dialog that names the object
- Forms show inline validation messages from the server error mapping (`errors` object)
- Keyboard: every action reachable with Tab. Focus is visible. Dialogs trap focus and close with Escape

---

## 12. Sprint Planning & Timeline

### 12.1 Communication Cadence

| Meeting | Frequency | Duration | Participants | Output |
|---------|-----------|----------|--------------|--------|
| Daily standup (or async text) | Every working day | 15 minutes max | Developers, Tech Lead | Progress, blockers |
| Sprint planning | Start of each sprint (2 weeks) | 1 to 2 hours | Whole team | Sprint backlog, commitment |
| Sprint review and demo | End of each sprint | 1 hour | Whole team + stakeholders | Demo of working features, feedback |
| Sprint retrospective | End of each sprint | 45 minutes | Whole team | Improvement actions |
| Weekly sync | Every Friday | 30 minutes | Product Owner, Tech Lead | Progress, risks, scope decisions |

**Standup format (async text is fine):**
```
1. What did I finish yesterday?
2. What am I working on today?
3. Any blockers?
```

**Reporting to stakeholders:**
- Weekly summary every Friday (written, shared in the team channel)
- Demo at the end of each sprint, on staging (not only a written report)
- Risks and scope changes are escalated the same day, not at the next meeting

### 12.2 Deployment Strategy and Phases

**Deployment rule:** JagoBridge is deployed to **production once**, when all P0 and P1 features are accepted on
staging. Staging is updated on every merge to `develop`. No partial production releases.

**Release criteria (all must be true before the production deployment):**
- [ ] All P0 and P1 features accepted (Section 15)
- [ ] Gateway tests GW-01 to GW-20 passing
- [ ] Load, limit-race, and usage reconciliation tests passed (Section 8.7)
- [ ] Security review completed (Section 14, R-05)
- [ ] Usage notice approved (Section 10.4)
- [ ] Team UAT completed with at least 5 members on staging, and no open P0 defects
- [ ] Rollback drill completed on staging (Section 6.3)
- [ ] Backups verified with a restore test
- [ ] PRD status changed to `Approved`

| Phase | Deliverable | Duration | Target Date |
|-------|------------|----------|-------------|
| **Phase 0** | Setup: repo, CI/CD, boilerplate, database, staging environment, 9router connection verified | 1 week | `[date]` |
| **Phase 1** | Core: authentication, invitations, user management, access profiles, model catalog and sync, model access control | 5 weeks | `[date]` |
| **Phase 2** | Gateway and limits: AI gateway, feature entitlements, 5-hour and weekly limits, API keys, usage dashboard | 3 weeks | `[date]` |
| **Phase 3** | Playground, quota warnings, audit log, usage export, settings | 2 weeks | `[date]` |
| **Phase 4** | Hardening: load tests, security review, UAT by team, rollback drill | 2 weeks | `[date]` |
| **Phase 5** | **Single production deployment** and monitoring, then post-release backlog (P2) | 1 week | `[date]` |

**Estimated total:** about 14 weeks from kickoff to production, using two-week sprints.

### 12.3 Sprint Breakdown

#### Sprint 1: Phase 0 (Setup)
**Goal:** Environment is ready. Everyone can run the project locally and on staging. 9router is verified (Q-01, Q-02).

| Task | PIC | Estimate | Status |
|------|-----|----------|--------|
| Init repo, branch strategy, and PR template | [Name] | 0.5 day | Todo |
| Setup React project (Vite, TypeScript, Tailwind, shadcn/ui, React Router) | [Name] | 0.5 day | Todo |
| Setup Express + TypeScript boilerplate with response, error, and config helpers | [Name] | 1 day | Todo |
| Setup PostgreSQL, Redis, and Knex. Create initial migration | [Name] | 1 day | Todo |
| Seed migration: features, default profiles (values in Q-08) | [Name] | 0.5 day | Todo |
| Setup GitHub Actions CI (lint, test, build) | [Name] | 0.5 day | Todo |
| Deploy staging (Docker Compose, Nginx, TLS) | [Name] | 1 day | Todo |
| Setup Sentry and `/health` endpoint | [Name] | 0.5 day | Todo |
| Verify 9router: `GET /v1/models`, one non-streaming and one streaming call, usage fields (Q-01, Q-02) | [Name] | 1 day | Todo |

#### Sprint 2: Phase 1 (Accounts)
**Goal:** Invite, accept, sign in, change password, and sign out work end to end. Lockout and token rotation work.

| Task | PIC | Estimate | Status |
|------|-----|----------|--------|
| Backend: CLI `create-admin` and login endpoint with lockout | [Name] | 1.5 days | Todo |
| Backend: refresh token rotation and reuse detection | [Name] | 1 day | Todo |
| Backend: invitations (create, resend, revoke, accept) with email sending | [Name] | 2 days | Todo |
| Backend: rate limiting for login and management API | [Name] | 0.5 day | Todo |
| Frontend: login, accept invitation, change password pages | [Name] | 2 days | Todo |
| Frontend: auth refresh logic (one retry), route guard, usage notice page | [Name] | 1.5 days | Todo |
| Tests: auth integration tests (lockout, rotation, reuse) | [Name] | 1 day | Todo |

#### Sprints 3 to 8: Summary

| Sprint | Phase | Goal |
|--------|-------|------|
| 3 | Phase 1 | Users (list, detail, deactivate, reset password) and access profiles (CRUD, default profile, delete guard) |
| 4 | Phase 1 | Model catalog: sync from 9router, enable, rename, multiplier, capabilities, sync schedule; model access matrix and overrides |
| 5 | Phase 2 | AI gateway: `/v1/models`, `/v1/chat/completions`, streaming, pipeline steps 1 to 4, upstream client, OpenAI errors. API keys |
| 6 | Phase 2 | Feature entitlements, RPM and concurrency, 5-hour and weekly limits, usage recording, usage summary API, usage dashboard |
| 7 | Phase 3 | Playground, quota warnings, audit log, usage export, settings page and connection test |
| 8 | Phase 4 | Load tests, limit-race tests, reconciliation, security review, UAT with team, fixes, rollback drill |

Phase 5 (production deployment) happens after Sprint 8 is accepted, following the production checklist in Section 15.

---

## 13. Dependencies

### 13.1 Internal Dependencies

| Task / Feature | Depends On | Notes |
|----------------|-----------|-------|
| All features except F-01 and F-02 | F-01 Authentication | Gate for everything |
| Model access (F-06) | F-05 Model catalog | Needs models to grant |
| Gateway (F-09) | F-05, F-06, F-07, F-08, F-10 | Pipeline steps depend on each one |
| Usage limits (F-08) | F-09 usage recording | Limits are computed from recorded events |
| Quota warnings (F-15) | F-08 usage summary API | UI reads the same data |
| Playground (F-14) | F-09 pipeline | Uses the same checks and recording with `source = playground` |
| Usage export (F-17) | F-11 and F-08 | Same data and filters |
| Production deployment | All P0 and P1 done, Section 12.2 criteria met | Order cannot be changed |

### 13.2 External Dependencies

| Dependency | Provider | Status | PIC | Deadline | Risk |
|-----------|---------|--------|-----|----------|------|
| 9router API access and team upstream key | 9router | Todo | [Name] | Before Sprint 1 ends | High |
| 9router API compatibility and usage reporting confirmed (Q-01, Q-02) | 9router | Todo | [Name] | Before Sprint 1 ends | High |
| 9router data policy confirmed (Q-10) | 9router | Todo | [Name] | Before Sprint 2 ends | High |
| Server or VM provisioned with domain and TLS | Hosting provider | Todo | [Name] | Before Sprint 1 ends | High |
| SMTP provider account | To be chosen (Q-11) | Todo | [Name] | Before Sprint 2 starts | Medium |
| Sentry project | Sentry | Todo | [Name] | Before Sprint 1 ends | Low |
| Design (Figma) for console screens | Internal Designer | Todo | [Name] | Before Sprint 3 starts | Medium |
| Usage notice text approved | Product Owner, legal (if available) | Todo | [Name] | Before Phase 4 | Medium |

### 13.3 Library Dependencies

**Backend (`package.json`, minimum versions, pin at setup):**
```json
{
  "dependencies": {
    "express": "^4.19.0",
    "knex": "^3.1.0",
    "pg": "^8.11.0",
    "ioredis": "^5.4.0",
    "rate-limit-redis": "^4.2.0",
    "express-rate-limit": "^7.3.0",
    "zod": "^3.23.0",
    "jsonwebtoken": "^9.0.2",
    "bcryptjs": "^2.4.3",
    "cookie-parser": "^1.4.6",
    "helmet": "^7.1.0",
    "cors": "^2.8.5",
    "nodemailer": "^6.9.0",
    "pino": "^9.2.0",
    "pino-http": "^10.0.0",
    "@sentry/node": "^8.10.0"
  },
  "devDependencies": {
    "typescript": "^5.4.0",
    "tsx": "^4.15.0",
    "@types/express": "^4.17.21",
    "@types/node": "^20.14.0",
    "vitest": "^1.6.0",
    "@vitest/coverage-v8": "^1.6.0",
    "supertest": "^7.0.0",
    "msw": "^2.3.0",
    "testcontainers": "^10.10.0",
    "@faker-js/faker": "^8.4.0",
    "eslint": "^8.57.0",
    "typescript-eslint": "^7.13.0",
    "prettier": "^3.3.0",
    "husky": "^9.0.0",
    "lint-staged": "^15.2.0"
  }
}
```

**Frontend (`package.json`, minimum versions, pin at setup):**
```json
{
  "dependencies": {
    "react": "^18.3.0",
    "react-dom": "^18.3.0",
    "react-router-dom": "^6.24.0",
    "@tanstack/react-query": "^5.45.0",
    "react-hook-form": "^7.52.0",
    "@hookform/resolvers": "^3.6.0",
    "zod": "^3.23.0",
    "recharts": "^2.12.0",
    "lucide-react": "^0.400.0",
    "tailwind-merge": "^2.3.0",
    "clsx": "^2.1.0",
    "@sentry/react": "^8.10.0"
  },
  "devDependencies": {
    "vite": "^5.3.0",
    "@vitejs/plugin-react": "^4.3.0",
    "typescript": "^5.4.0",
    "tailwindcss": "^3.4.0",
    "vitest": "^1.6.0",
    "@testing-library/react": "^16.0.0",
    "@playwright/test": "^1.45.0",
    "eslint": "^8.57.0",
    "prettier": "^3.3.0"
  }
}
```

---

## 14. Risks & Mitigations

| ID | Risk | Likelihood | Impact | Mitigation | Owner |
|----|------|-----------|--------|------------|-------|
| R-01 | 9router is slow, down, or changes its API | Medium | High | Adapter layer in `upstream-client.ts`, timeouts, retry once before streaming, `/health` upstream check, contract tests against recorded responses | Tech Lead |
| R-02 | Scope creep, new requests during development | High | High | PRD freeze after approval. New items go to the P2 backlog unless the Product Owner approves a trade-off | PM |
| R-03 | Limits can be bypassed by parallel requests | Medium | High | Concurrency cap per user (5 in flight), atomic counters in Redis for RPM and in-flight, limit-race test in Section 8.7 | Tech Lead |
| R-04 | Upstream does not report usage for streams | Medium | Medium | Estimate fallback, flagged in records (`usage_estimated`), reconciliation check before release | Tech Lead |
| R-05 | Team prompts sent to a third party (9router) with unknown data handling | Medium | High | Confirm 9router data policy (Q-10), tell the team what goes upstream (usage notice), no prompt storage for API traffic, security review before release | Product Owner + Tech Lead |
| R-06 | API key or token leak | Low | Critical | Hashed storage, show-once keys, immediate revocation, short token lifetime, refresh reuse detection, no secrets in logs | Tech Lead |
| R-07 | Team member unavailable mid-sprint | Medium | Medium | Clear documentation, code review required, knowledge sharing sessions | PM |
| R-08 | Data breach or personal data leak | Low | Critical | Encryption at rest, no PII in logs, breach response plan with named contacts, access limited to named admins | Tech Lead + PM |
| R-09 | Usage table grows and slows the 5-hour and weekly queries | Medium | Medium | Indexes on (user_id, created_at), retention job (Section 10.1), query time monitoring. Partition by month if needed later | Tech Lead |
| R-10 | Gateway outage stops all team work | Low | High | Health monitoring, emergency switch `GATEWAY_ENABLED`, documented rollback (Section 6.3), no bypass that shares the upstream key | Tech Lead |
| R-11 | Production migration fails | Low | Critical | Test `down()` in staging, backup before migration, rollback procedure, deployment in a low-usage window | Tech Lead |
| R-12 | Limit policy values are wrong for real usage | Medium | Medium | Start with the proposed defaults (Q-08). Review after two weeks of staging UAT. Limits are changeable without a release | Product Owner |

---

## 15. Definition of Done (DoD)

### Feature Level

- [ ] All acceptance criteria for the feature (Section 4.3) are met
- [ ] Unit tests written and passing
- [ ] Integration tests for the related endpoints passing
- [ ] No breaking changes to other features
- [ ] API documentation (`docs/API.md`) updated if an endpoint changed
- [ ] Tested on staging in Chrome and on a phone-size viewport
- [ ] No unhandled errors in Sentry for the feature during staging use
- [ ] Code reviewed by at least one other person, all comments resolved
- [ ] PR merged to `develop`

### Sprint Level

- [ ] All sprint tasks completed, or a clear reason is written for any that were not
- [ ] Demo runs on staging without errors
- [ ] Sprint retrospective held
- [ ] Next sprint backlog groomed

### Release Level (Production)

- [ ] All feature-level DoD met for every P0 and P1 feature
- [ ] Gateway tests GW-01 to GW-20 passing
- [ ] Load and limit-race tests passed against the targets in Section 2.5 and Section 8.7
- [ ] Usage reconciliation at 100% for non-estimated requests
- [ ] Security review completed and critical findings fixed
- [ ] Rollback plan prepared, including database rollback, and drilled on staging
- [ ] Monitoring active: Sentry, uptime monitor, gateway dashboard
- [ ] Usage notice approved and shown at first sign-in
- [ ] Backups configured and a restore test completed
- [ ] README and deployment guide updated
- [ ] Team UAT signed off by the Product Owner

---

## 16. Open Questions

| ID | Question | Proposed Default | Owner | Deadline | Status |
|----|---------|------------------|-------|----------|--------|
| Q-01 | Does 9router expose `GET /v1/models` and `POST /v1/chat/completions` in OpenAI format, including SSE streaming? | Yes (A-01). Verify in Sprint 1 | Tech Lead | End of Sprint 1 | Open |
| Q-02 | Does 9router return token usage in non-streaming responses and in the final stream chunk when requested? | Yes. If not, estimation is used and flagged | Tech Lead | End of Sprint 1 | Open |
| Q-03 | What is the limit unit: weighted tokens, request count, or cost? And is it acceptable that an admitted request can finish above the limit (Decision D-02)? | Weighted tokens. Yes, the next request is blocked | Product Owner | Before Sprint 2 | Open |
| Q-04 | Are the 5-hour and weekly windows rolling, or does the weekly window reset on a fixed day and time? | Both rolling. Alternative: weekly reset on Monday 00:00 (WIB) | Product Owner | Before Sprint 2 | Open |
| Q-05 | Is the feature list correct (`streaming`, `tool_calling`, `vision_input`, `json_mode`)? And is a responsive web console (not a mobile app) acceptable? | Yes and yes | Product Owner | Before Sprint 2 | Open |
| Q-06 | Are limits per person only, or does the team also need a shared pool for the whole team? | Per person only in release 1 | Product Owner | Before Sprint 3 | Open |
| Q-07 | Confirm retention periods: usage 180 days, audit 365 days, playground 90 days. Is a legal review needed for UU PDP? | Yes, as written in Section 10.1 | Product Owner | Before Phase 4 | Open |
| Q-08 | Confirm default profile values (below) | See proposed values | Product Owner | Before Sprint 1 ends | Open |
| Q-09 | Is single sign-on (SSO) or Google sign-in needed later? | No for release 1 | Product Owner | Before Sprint 2 | Open |
| Q-10 | Does the 9router data policy allow team prompts and responses to be processed? What does 9router store, and for how long? | Must be confirmed. Release is blocked until it is | Tech Lead + Product Owner | Before Sprint 2 ends | Open |
| Q-11 | Which SMTP provider, hosting provider, and domain will be used? | Any SMTP provider with transactional email. Domain under the team | Infra owner | Before Sprint 1 ends | Open |
| Q-12 | Who are the initial admins, and how many users are expected at launch? | 2 admins. Up to 100 users | Product Owner | Before Sprint 1 ends | Open |
| Q-13 | Confirm the Node.js stack: Express (backend framework), Knex (migrations and queries), and React with Vite (single-page app, no Next.js) | Yes. Express, Knex, and Vite | Tech Lead | Before Sprint 1 ends | Open |

**Proposed default limit values for Q-08 (per profile, weighted tokens, `0` = unlimited):**

| Profile | 5-Hour Limit | Weekly Limit | RPM | Max Output per Request | Allow All Models | Features |
|---------|-------------|--------------|-----|------------------------|------------------|----------|
| **Member** (default) | 500,000 | 2,000,000 | 30 | 4,096 | No (selected models) | streaming |
| **Power User** | 2,000,000 | 8,000,000 | 60 | 8,192 | No (selected models) | streaming, tool_calling, json_mode |
| **Admin** | 0 (unlimited) | 0 (unlimited) | 0 (unlimited) | 0 (provider default) | Yes | All |
| **Vision** | 1,000,000 | 4,000,000 | 30 | 4,096 | No (selected models) | streaming, vision_input |

---

## 17. Changelog

| Version | Date | Change | Author |
|---------|------|--------|--------|
| v1.0 | 08/10/2026 | Initial draft. Based on team requirements (9router as model source, per-person model access, feature entitlements, 5-hour and weekly limits, single deployment after completion) and the KroomBridge reference analysis | Darren |
| v1.1 | 08/10/2026 | Renamed project to JagoGate (API key prefix changed from `mh_` to `jg_`). Status set to Ready. Author and team set | Darren |
| v1.2 | 08/10/2026 | Renamed project from JagoGate to JagoBridge (API key prefix changed from `jg_` to `jb_`) | Darren |
| v1.3 | 08/10/2026 | Tech stack changed to React (frontend) and Node.js with Express and TypeScript (backend). PostgreSQL kept. Knex replaces Alembic for migrations. Color palette set to clean white, light gray, and blue. Added Q-13 | Darren |

---

## 18. Appendix

### Glossary

| Term | Definition |
|------|-----------|
| MVP | Minimum Viable Product. In this project, release 1 (all P0 and P1 features) |
| PRD | Product Requirements Document. This document |
| P0 / P1 / P2 / P3 | Priority levels. P0 is most critical. P3 is not planned |
| DoD | Definition of Done |
| RACI | Responsible, Accountable, Consulted, Informed |
| AC | Acceptance Criteria |
| Soft Delete | Record is kept in the database. Only `deleted_at` is set |
| p95 | 95th percentile. 95% of requests are faster than this value |
| Token Rotation | Each refresh issues a new refresh token. The old one stops working |
| Refresh Token Reuse | Using a token that was already rotated. Treated as a security event |
| PII | Personally Identifiable Information (name, email, phone number, etc.) |
| UU PDP | Indonesian Personal Data Protection Law, Law No. 27 of 2022 |
| 9router | The upstream LLM gateway at `https://9router.jagoai.dev/v1`, our model source |
| Upstream | Any service JagoBridge forwards requests to (currently 9router only) |
| OpenAI-compatible | Same request and response format as the OpenAI Chat Completions API |
| SSE | Server-Sent Events. Streaming format used for token-by-token responses |
| Public Name | The model name clients use in requests. Set by admin, unique |
| Upstream ID | The model ID as returned by 9router. Used when forwarding requests |
| Access Profile | A named bundle of allowed models, features, and limits. Assigned to users |
| Override | A per-user allow or deny for one model or feature. Wins over the profile |
| Feature Entitlement | Permission to use a request capability (streaming, tool calling, vision input, JSON mode) |
| Token Multiplier | Factor applied to token counts for each model, so expensive models use more of the limit |
| Weighted Token | Token count after applying the token multiplier. Unit used for all limits |
| Rolling Window | A time window measured back from now (for example, the last 5 hours), not a fixed reset time |
| 5-Hour Window | Rolling window of 5 hours used for the 5-hour token limit |
| Weekly Window | Rolling window of 7 days used for the weekly token limit |
| RPM | Requests per minute |
| Concurrency Limit | Maximum number of requests from one user in progress at the same time |
| Retry-After | HTTP header telling the client how many seconds to wait before retrying |
| Limit Value `0` | Means unlimited for profile and override limits |
| Limit Value `-1` | Header value that means unlimited |

### References

- Upstream base URL: `https://9router.jagoai.dev/v1`
- Reference analysis: KroomBridge API Gateway Console (`dokumentasi_kroombridge.txt`)
- PRD template: Team PRD Template v3.0 (Full Edition)
- OpenAI Chat Completions API reference (compatibility target): `https://platform.openai.com/docs/api-reference/chat`
- Link to Figma file: `[to be added]`
- Link to meeting notes: `[to be added]`
- Link to usage notice draft: `[to be added]`
- Link to 9router documentation and data policy: `[to be added after Q-10]`

---

> **AI Context Note: READ THIS BEFORE GENERATING CODE**
>
> This document is the single source of truth for this project.
> When generating or modifying code, always refer to:
>
> - **Section 6.1**: Tech stack (library names and versions)
> - **Section 6.3**: Database schema (tables, columns, types, relationships, indexes)
> - **Section 6.4**: API contract (request and response formats, status codes, error codes, rate limit headers)
> - **Section 6.5**: Project structure and `.env.example`
> - **Section 7**: Coding standards (naming, patterns, linting)
> - **Section 4.3**: Acceptance criteria for each feature
> - **Section 2.3**: Release scope (do not implement P2 items)
> - **Section 10**: Data privacy (never log PII, prompts, responses, tokens, or keys)
>
> Do not create files outside the structure in Section 6.5.
> Do not use a technology that is not in Section 6.1 without confirmation.
> Management API responses MUST use the standard format in Section 6.4.
> Gateway (`/v1/*`) responses MUST use the OpenAI-compatible format in Section 6.4 (the documented exception).
> Access, feature, and limit checks MUST live only in `gateway/pipeline.ts`. Never bypass them.
> The upstream API key MUST never be sent to a client, stored in the database, or written to logs.
> Every endpoint MUST include the rate limit headers defined in Section 6.4.
