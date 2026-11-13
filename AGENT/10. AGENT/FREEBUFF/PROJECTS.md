# 📚 Project Catalog — JagoAI

> Everything lives under `D:\1. ASET JAGOAI\2. VIBE CODED\`.
> Update this table as projects change status. Check subfolders for details.

## Main Projects

| Project | Path | Stack | Status / Notes |
|---------|------|-------|----------------|
| **JagoAI School** (LMS) | `2. VIBE CODED\jagoaischool` | React 19, Vite 6, Express + TS, PostgreSQL 16 (Docker :5434) | ✅ Running locally; migrated MySQL→Postgres 2026-08-01; 3 roles (learner/tentor/admin) |
| **JagoCV** | `2. VIBE CODED\JagoCV` | — | — |
| **JagoFinance** | `2. VIBE CODED\JagoFinance` | — | — |
| **JagoNota** | `2. VIBE CODED\JagoNota` | — | — |
| **AutoCashier** | `2. VIBE CODED\AutoCashier-`, `Autocashier-app`, `autocashier_kasir`, `AutoCashier_mobile` | — | Multiple variants (web/mobile/kasir) |
| **MBG (Music By God)** | `2. VIBE CODED\MBG (Music By God)` | — | — |
| **ComputerVision** | `2. VIBE CODED\ComputerVision` | — | — |
| **app_stasiun_mini** | `2. VIBE CODED\app_stasiun_mini` | — | — |
| **Monitor Lt. 1** | `2. VIBE CODED\Monitor Lt. 1` | — | — |
| **Feby-Firta-Portofolio** | `2. VIBE CODED\Feby-Firta-Portofolio` | — | — |
| **personal porto** | `2. VIBE CODED\personal porto` | — | — |

## JagoAI School — Key Facts (most worked-on)

- **Login (dev):** `alex@jagoai.com` / `jagoai_dev_admin_2026` (change before prod)
- **DB:** `jagoai` / `jagoai_dev` @ `localhost:5434/jago_ai_school` (docker-compose)
- **Dev run:** `docker compose up -d` → `npm run dev` (Vite :3000, API :3005)
- **Docs to consult:** `README.md`, `DEVELOPMENT.md` (postgres-migration rules — critical)
- **Known bugs:** `users.last_active` never written → `/api/users/online` empty; 96 pre-existing TS errors in `src/learner/pages/community/`
- **Postgres shim trap:** new columns need `npm run gen:column-case` or they return `undefined` silently
