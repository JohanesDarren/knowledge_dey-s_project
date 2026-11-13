# 🧩 Phase 5 (Tentor): Feedback, Complain & Rating — Implementation Plan

**Module Owner:** Darren · **Branch:** `darren` (⚠️ changes ONLY on this branch — never merge elsewhere)
**Status:** 🟡 PLAN — awaiting approval before any code is written
**Date:** 2026-08-04

---

## 0. Pre-flight — verified state of `darren` branch (2026-08-04)

| Item | State on `darren` |
|:--|:--|
| Base module (Phases 1–4) | ✅ Committed (`c08e094` + `7bf39bd`) — learner Support page, admin Support/Analytics, all 4 feedback POSTs, RBAC |
| `support.routes.ts` | ✅ POST/GET own /GET all /PUT (reply + notification) /DELETE /config — present |
| `feedback.routes.ts` | ✅ POST ecol · tentor-ratings · platform · learning-path + GET aggregates + PUT moderate |
| `tentor_ratings` table | ✅ `id, tentorId, learnerId, courseId, rating, reviewText, teachingSkill, communication, helpfulness, status, createdAt, updatedAt` |
| Learners who rated | ⚠️ 0 rows in `tentor_ratings` right now (feature exists, no data yet — fine, UI handles empty state) |
| **Later endpoint-first work** (`/mine` endpoints, `GET /api/support/:id`, filters on `/all`, `ticketNo`, delete-guard) | ❌ **NOT on this branch** — those edits were never committed to `darren`; only the docs in `FREEBUFF/` describe them |
| Learner page branding | 🟡 WhatsApp/email constants present, but no `ticketNo` badge, no priority filter UI, no delete button |
| DB `app_settings` | ✅ `supportWhatsApp=6282115190863`, `supportEmail=jagoai.business@gmail.com` seeded |
| Tentor identity | `req.user` (session) — `name` + `id`; `authorize.ts` grants `instructor|tentor|admin` on `/api/tentor/*` |
| Tentor app | ✅ `src/tentor/` (30 components, TentorApp tabs incl. `reviews`) — **no ratings/support page yet** |

> ⚠️ **Known gap to surface:** the "endpoint-first" backend work I did earlier (documented in `jagoai_complain_feedback_api_endpoints.md`) is **not present in the `darren` working tree**. This phase will **re-add the few endpoints the tentor page needs** (scoped ratings read) as part of its own scope, rather than assuming they exist. (If you want the full endpoint-first + QA-fix set restored too, say so — it's a separate step.)

---

## 1. Scope — what this phase builds (tentor side ONLY)

Two new tentor-facing pages inside `src/tentor/`, plus minimal backend to feed them:

1. **⭐ My Ratings** — a tentor sees the learner ratings they received:
   - Aggregate cards: average overall, teaching skill, communication, helpfulness + total count
   - Breakdown list: each rating (learner name, course, stars, review text, date)
   - Empty state ("Belum ada rating")
2. **🛟 Support / Komplain** — tentor files & tracks tickets (same `support_tickets` system as learner):
   - Reuse `POST /api/support` + `GET /api/support` (own tickets) + `GET /api/support/config`
   - Same brand channels: WhatsApp `+62-821-1519-0863`, email `jagoai.business@gmail.com`
   - Ticket list with status badges + priority, same visual language as learner page

**Out of scope (not now):** tentor platform feedback form, tentor ECOL, admin-side changes, restoring the entire lost endpoint-first work, merging to any branch.

---

## 2. Backend steps (small, additive)

| # | Step | File |
|:--|:--|:--|
| B1 | **Add `GET /api/tentor-ratings/:tentorId`** — scoped read for the logged-in tentor's OWN ratings: `WHERE tentorId = ? AND status = 'PUBLISHED'`, return rows + aggregate (avg rating, teachingSkill, communication, helpfulness, count) in one payload. Must be registered **after** the aggregate `GET /api/tentor-ratings` (no route-shadowing). Guard: only `instructor\|tentor\|admin`, and tentor may only read their own `tentorId` (403 otherwise) | `server/routes/feedback.routes.ts` |
| B2 | **RBAC rule** in `authorize.ts` — `GET /api/tentor-ratings/:tentorId` → `instructor, tentor, admin` (AUTH). Ensure it doesn't break the existing aggregate route / admin PUT | `server/middleware/authorize.ts` |
| B3 | **Verify** `POST /api/support` + `GET /api/support` work for a tentor session (they're user-agnostic — expect ✅, only add a role rule if missing) | `server/routes/support.routes.ts` / `authorize.ts` |

> No new tables, no migrations, no changes to learner/admin behavior.

---

## 3. Frontend steps (tentor app)

| # | Step | File(s) |
|:--|:--|:--|
| F1 | **New `TentorRatings` component** — fetch `GET /api/tentor-ratings/:tentorId` (tentorId = `jagoai_user_id`), aggregate cards + breakdown + empty state, brand palette (design system tokens only, no new colors/emoji) | `src/tentor/components/ratings/TentorRatings.tsx` (new) |
| F2 | **New `TentorSupport` component** — mirror learner Support UX: contact channels (WA/email from config w/ fallback), create-ticket form (subject, category, priority), own ticket list with status badges, responsive (no clipping/overflow) | `src/tentor/components/support/TentorSupport.tsx` (new) |
| F3 | **Wire nav** — add `ratings` + `support` to `NavItem` type and `TentorApp.tsx` tab rendering; add sidebar entries (icons: ⭐→`Star`, 🛟→`LifeBuoy`/`Headset` from lucide, matching existing icon style) | `src/tentor/types.ts`, `src/tentor/TentorApp.tsx`, `src/tentor/components/layout/Sidebar.tsx` |
| F4 | **i18n** — add all new strings to `tentor` namespace in `src/locales/id/tentor.json` + `en/tentor.json` (follow existing 2-space/CRLF format; no missing keys, no emoji) | `src/locales/id/tentor.json`, `src/locales/en/tentor.json` |

---

## 4. Validation & QA steps

| # | Step |
|:--|:--|
| V1 | `npx tsc --noEmit` — 0 new errors in changed files (baseline: 96 pre-existing in `community/`) |
| V2 | **E2E script** (`qa_tentor_e2e.sh`, filed to `FREEBUFF/`): seed a tentor + 2–3 ratings for them (direct DB), then verify — 401 unauth, 200 own-ratings (rows + aggregate), 403 cross-owner (tentor A reads tentor B), PUBLISHED-only filtering, support: create ticket → own list → config values, cleanup after |
| V3 | Vite smoke: 0 transform errors on the 2 new modules; i18n coverage check (id/en tentor namespace) |
| V4 | DB left clean (all QA rows removed) |

---

## 5. Docs & handoff

| # | Step |
|:--|:--|
| D1 | Update `phase_5_..._implementation_plan.md` → status ✅ with implementation report |
| D2 | Update `jagoai_feedback_module_complete_summary.md` (new §15 Tentor phase) |
| D3 | Update `jagoai_complain_feedback_api_endpoints.md` (tentor-ratings/:tentorId added) |
| D4 | **Branch discipline:** commit ONLY to `darren`. No merge, no push to other branches unless you ask. |

---

## 6. Risk notes

- **Route order:** `/:tentorId` must not shadow the aggregate `GET /api/tentor-ratings` (Express matches in registration order — safe if added after).
- **Identity:** tentorId used in ratings must equal the tentor's user id (`jagoai_user_id`). Will verify against how the learner POST stores `tentorId` before wiring.
- **No data today:** `tentor_ratings` is empty → the empty-state UI is a first-class requirement.
- **Lost work:** the earlier endpoint-first additions are not on `darren`. This plan only re-adds what this phase needs; full restoration is a separate decision.
