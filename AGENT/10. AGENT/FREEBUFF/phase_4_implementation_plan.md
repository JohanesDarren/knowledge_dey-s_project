# Phase 4 Implementation Plan — Admin Analytics & Dashboard

**Author:** Darren's Freebuff Agent
**Date:** 2026-08-03
**Project:** JagoAI School (`D:\1. ASET JAGOAI\2. VIBE CODED\jagoaischool`)
**Module:** Feedback, Complain & Rating — Phase 4 of 4 (Phases 1–3 ✅)

> ⚠️ **READ FIRST — this plan is for review.** No code has been changed yet. The user reviews this document and grants permission before implementation begins.

---

## 1. Current State (verified in code + live DB)

| Area | Status |
|:---|:---|
| **Backend analytics APIs** | ✅ **All ready** (built Phase 1, tables migrated in Phase 3) — see table below |
| **RBAC** | ✅ All 4 admin GET endpoints are **admin-only** (`server/middleware/authorize.ts` lines 114–129, verified via curl 200 admin / 403 learner) |
| **Live data** | ⚠️ Tables exist but are **empty** (dev DB) — analytics page needs solid empty states |
| **Admin routing** | ✅ Tab-based (`AdminApp.tsx` `renderContent()` switch + `Sidebar.tsx` `RAW_MENU_ITEMS`) — same pattern as Support (Phase 2) |
| **i18n** | ✅ `admin:nav.analytics` ("Analitik") key **already exists** in both locales — no nav key needed, but page content keys are new |
| **Reusable UI** | ✅ `DataTable` (built-in pagination, Phase-6 convention), `Symbol`, `NotificationProvider` toasts, recharts v3.8.1 (Dashboard), KPI-card pattern (Support.tsx) |

### Ready admin APIs (no backend work required)
| Endpoint | Returns | RBAC |
|:---|:---|:---|
| `GET /api/tentor-ratings` | **Aggregated tentor analytics** — `tentorId, tentorName, tentorAvatar, totalRatings, avgRating, avgTeachingSkill, avgCommunication, avgHelpfulness` (GROUP BY, sorted by avg) | admin |
| `GET /api/tentor-ratings/:tentorId` | Individual published ratings for one tentor with `learnerName, learnerAvatar, courseTitle, reviewText` | public (unlisted) |
| `GET /api/ecol` | All ECOL submissions with `learnerName, courseTitle, learningPathTitle, overallRating, contentQuality, instructorRating, platformExperience, feedbackText, suggestions, surveyData` | admin |
| `GET /api/learning-path-feedback` | All LP feedback with `learnerName, learningPathTitle, rating, difficulty, wouldRecommend, feedbackText` | admin |
| `GET /api/feedback` | All platform feedback with `userName, category, rating, feedbackText, status, adminReply` | admin |
| `PUT /api/feedback/:id` | Reply / update platform feedback (`status`, `adminReply`) | admin |
| `PUT /api/tentor-ratings/:id` | Moderate a tentor rating (`status` PUBLISHED/HIDDEN) | admin |

---

## 2. Scope (from the Phase 4 breakdown)

The breakdown lists 2 tasks. My planned scope:

1. **Analisis Mentor Masuk di Tentor** — tentor performance analytics (aggregated ratings + sub-dimensions + drill-down into individual reviews) ← *primary*
2. **Analisis Rating di Admin** — filter/sort/analyze all feedback feeds (ECOL submissions, learning-path feedback, platform feedback) + moderation actions

### Out-of-scope decisions (flag if you disagree)
- **No new backend endpoints.** All analytics data is already served and admin-gated. Phase 4 is **pure admin frontend**.
- **Pagination:** client-side via the shared `DataTable` (already built, Phase-6 convention). It satisfies the breakdown's "pagination for large sets" requirement without touching Phase-1 queries. *(If you prefer server-side `?limit/offset`, I can add it — say so.)*
- **No changes to learner-facing UI.**
- **Charts:** recharts (already a dependency) — one bar chart for tentor averages + a rating-distribution breakdown. Keep it light; the page's core is tables + KPI cards.

---

## 3. Task Breakdown

### Task A — New admin page: `src/admin/pages/Analytics.tsx`
One page with **3 sub-tabs** (internal `activeTab` state, mirroring Support/Gamification pattern):

**Tab 1 — Tentor Analytics ("Analisis Tentor")**
- **KPI cards:** total tentors rated, total ratings, overall avg rating, best tentor
- **Sortable table** (`DataTable`): tentor (avatar+name), total ratings, avg rating (star display via `StarRating` readOnly), avg teaching / communication / helpfulness, mini trend (↑↓ vs overall avg)
- **Bar chart** (recharts): avg rating per tentor
- **Drill-down:** click a tentor → side panel/modal lists individual ratings via `GET /api/tentor-ratings/:tentorId` (learner name, course, stars, review text)
- **Moderation:** `PUT /api/tentor-ratings/:id` to hide/restore a rating (with toast)

**Tab 2 — ECOL Submissions**
- KPI cards: total ECOL, avg overall, avg content quality, avg instructor, avg platform
- **DataTable:** learner, course/learning-path, overall + sub-dimension stars, feedback text, suggestions, submitted date
- Filter by course title search; expandable row or modal to read full qualitative feedback + `surveyData` chips

**Tab 3 — Feedback & Complaints** (platform feedback + LP feedback)
- **Platform feedback DataTable:** user, category badge, rating, text, status badge (NEW/REPLIED), **reply button** → modal → `PUT /api/feedback/:id` (sets `adminReply` + status) with toast
- **LP feedback DataTable:** learner, path, rating, difficulty badge, would-recommend, text

### Task B — Wire the page into admin shell
- `src/admin/AdminApp.tsx` — import + `case 'analytics': return <Analytics />;`
- `src/admin/components/layout/Sidebar.tsx` — add to `RAW_MENU_ITEMS`: `{ id: 'analytics', labelId: 'admin:nav.analytics', icon: BarChart3 }` (lucide)
- `src/admin/components/layout/Header.tsx` — add `analytics: 'Analytics'` to `PAGE_TITLES`

### Task C — i18n (id + en)
- New `analytics` block in `src/locales/{id,en}/admin.json` — tab labels, KPI labels, table headers, modal strings (~40 keys)
- Reuse existing `admin:nav.analytics` for the sidebar
- Validate with a key-coverage script (Phase 2/3 lesson: run before + after)

### Task D — Validation
1. `npm run lint` — **0 errors in my files** (96 pre-existing `community/` errors documented, untouched)
2. **Seed some analytics data** (temp inserts into `tentor_ratings` + `ecol_submissions`) → verify all 4 GET endpoints return populated rows → verify admin-only RBAC (learner → 403) → clean up seed data
3. i18n key-coverage script (id + en)
4. Best-effort browser check (browser agent was flaky in earlier phases — typecheck + curl are the source of truth)

---

## 4. Files Changed (planned)

| File | Action |
|:---|:---|
| `src/admin/pages/Analytics.tsx` | **CREATE** — 3-tab analytics page (~500–600 lines) |
| `src/admin/AdminApp.tsx` | MODIFY — add `analytics` case |
| `src/admin/components/layout/Sidebar.tsx` | MODIFY — add sidebar item |
| `src/admin/components/layout/Header.tsx` | MODIFY — add `PAGE_TITLES` entry |
| `src/locales/{id,en}/admin.json` | MODIFY — new `analytics` block |

*(No server changes, no DB changes — everything is already live from Phases 1–3.)*

---

## 5. Risks / Notes

- **Empty DB:** all tables are empty in dev — the page must handle empty states gracefully (DataTable has this built in). Real analytics appear once learners submit feedback.
- **`surveyData`** is stored as a JSON string in `ecol_submissions` — parse defensively (`try { JSON.parse } catch`) before rendering chips.
- **`formatCurrency`/date handling:** ECOL timestamps are ISO strings (`submittedAt`); format with `new Date(...).toLocaleString()`.
- **RBAC is already enforced server-side** — the page itself also sits behind the admin shell (`AdminApp` only renders for `role === 'admin'`), so no extra auth work needed.
- **recharts import pattern:** mirror `RevenueChartCard.tsx` (named imports, `ResponsiveContainer`) — recharts v3.8.1 confirmed installed.

---

## 6. Suggested Order of Execution

1. Task C-i18n (write keys first so JSX compiles) → 2. Task A (Analytics page, 3 tabs) → 3. Task B (shell wiring) → 4. Task D validation (lint + seed + RBAC + i18n check) → 5. Code review → 6. Update `progress_report_phase2_3.md` with a Phase-4 section

---

*Review me! Approve to start, or tell me what to adjust (add server-side pagination, more/fewer tabs, chart types, etc.).*
