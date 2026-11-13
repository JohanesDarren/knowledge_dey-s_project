# 📚 Project Catalog — JagoAI

> Everything lives under `D:\1. ASET JAGOAI\2. VIBE CODED\`.
> Update this table as projects change status. Use `projects/` subfolder for per-project deep notes.

## Main Projects

| Project | Path | Stack | Status / Notes |
|---------|------|-------|----------------|
| **JagoAI School** (LMS) | `2. VIBE CODED\jagoaischool` | React 19, Vite 6, Express + TS, PostgreSQL 16 (Docker :5434) | ✅ Running locally; migrated MySQL→Postgres 2026-08-01; 3 roles (learner/tentor/admin) |
| **MBG (Music By God)** | `2. VIBE CODED\MBG (Music By God)` | Next.js + React 19 + Tone.js + FastAPI + Librosa | ✅ NLP backend + dark DAW UI built by ANTIGRAVITY (2026-07-29) |
| **JagoCV** | `2. VIBE CODED\JagoCV` | React+Vite+Express | ⏸ Paused (~3mo). 1 uncommitted file. CV generator + finance analyzer |
| **JagoFinance** | `2. VIBE CODED\JagoFinance` | React+Vite+Express+Supabase | ⏸ Paused (~5w). Financial management app |
| **JagoNota** | `2. VIBE CODED\JagoNota` | React+Vite+Supabase | ⏸ Paused (~7w). Receipt/invoice generator |
| **AutoCashier-app** | `2. VIBE CODED\Autocashier-app` | Monorepo (admin+kasir+vision) | ⏸ Paused (~9w). AutoCashier monorepo |
| **ComputerVision** | `2. VIBE CODED\ComputerVision` | React+Vite+Express | ⏸ Paused (~6w). Computer vision microservice |
| **AutoCashier-** | `2. VIBE CODED\AutoCashier-` | React+Vite+Supabase | ⏸ Paused (~2mo). AutoCashier legacy version |
| **autocashier_kasir** | `2. VIBE CODED\autocashier_kasir` | React+Vite+TensorFlow | ⏸ Paused (~3mo). POS with computer vision. 3 uncommitted files. |
| **AutoCashier_mobile** | `2. VIBE CODED\AutoCashier_mobile` | React Native/Expo | ⏸ Paused (~10w). Mobile AutoCashier |
| **app_stasiun_mini** | `2. VIBE CODED\app_stasiun_mini` | React+Express | ⏸ Paused. Mini station app |
| **Monitor Lt. 1** | `2. VIBE CODED\Monitor Lt. 1` | — | ⏸ Paused. Digital signage / kiosk monitor |
| **Feby-Firta-Portofolio** | `2. VIBE CODED\Feby-Firta-Portofolio` | — | ⏸ Portfolio (older variant) |
| **personal porto** | `2. VIBE CODED\personal porto` | Next.js+GSAP+Three.js | ⏸ Paused (~12d). 11 uncommitted files. Interactive portfolio |

> Status/last-commit inherited from sibling agent memory (HERMES/FREEBUFF, ~2026-07-28/29). Re-confirm git state before acting.

## JagoAISchool — Key Facts (most worked-on)

- **Login (dev):** `alex@jagoai.com` / `jagoai_dev_admin_2026` (change before prod)
- **DB:** `jagoai` / `jagoai_dev` @ `localhost:5434/jago_ai_school` (docker-compose)
- **Dev run:** `docker compose up -d` → `npm run dev` (Vite :3000, API :3005)
- **Docs to consult:** `README.md`, `DEVELOPMENT.md` (postgres-migration rules — critical)
- **Known bugs:** `users.last_active` never written → `/api/users/online` empty; 96 pre-existing TS errors in `src/learner/pages/community/`
- **Postgres shim trap:** new columns need `npm run gen:column-case` or they return `undefined` silently

## Active Shared Workstream — Feedback / Complain / Rating Module

A cross-agent task (Darren's jobdesk): build the **Feedback, Complain, & Rating** module for JagoAISchool.
Phased plan shared across ANTIGRAVITY / FREEBUFF / HERMES:
- **Phase 1:** Core system & DB schema (Complaints, Ratings, Feedbacks, ECOL)
- **Phase 2:** Complain system (Ticket, WA, Email, Article)
- **Phase 3:** Rating & feedback (general rating, rating tentor, feedback course, ECOL gateway)
- **Phase 4:** Admin analytics & dashboard (rating analysis, mentor analytics)

> See sibling `phase_1..4_*.md` and `darren_jobdesk.md` files. Cross-check FREEBUFF/HERMES for latest QA & handoff status before continuing.
