# JagoAISchool

**Path:** `D:\1. ASET JAGOAI\2. VIBE CODED\jagoaischool\JagoAISchool`
**Status:** 🔴 ACTIVE (most recent commits)
**Last Commit:** `d9f68d2 fix(tentor): translate incoming requests dashboard card keys into Indonesian in id/tentor.json` (2 hours ago)

## Tech Stack
- **Frontend:** React 19 + Vite + TypeScript + Tailwind v4
- **Backend:** Express + MySQL
- **Auth:** bcryptjs, cookie-parser, express-rate-limit
- **AI:** @google/genai (Google Generative AI)
- **OAuth:** @react-oauth/google
- **Sanitization:** dompurify

## Architecture
Three-role system:
- **admin/** — Admin dashboard
- **learner/** — Student-facing pages
- **tentor/** — Tutor (Indonesian for teacher) dashboard

Key directories: `src/`, `server/`, `public/`, `uploads/`, `dist/`, `scratch/`

## Scripts
- `npm run dev` — Vite frontend + Express backend concurrently (port 3000)
- `npm run server` — Backend only
- `npm run build` — Production build
- `npm run lint` — `tsc --noEmit`

## Known Issues & Conventions
- ~27 pre-existing TypeScript errors (from `tsc --noEmit`) — NOT regressions unless count rises
- Logo: `JagoAILogo` component (src/components/JagoAILogo.tsx) is single source of truth
- Brand color token: `brand` (deep purple/indigo)
- Logo should render clean — drop-shadow only, NO white bg/rounded box

## i18n Status (react-i18next)
- 6 namespaces: common, landing, auth, learner, tentor, admin
- Under `src/locales/{id,en}/`
- LanguageProvider + useLanguage hook in `src/i18n/`
- LanguageToggle: `variant='pill'` (navbars) and `variant='full'`
- Wired into: 4 navbars + 3 sidebars + auth page
- **COMPLETED:** Auth.tsx (63 keys), ALL Learner pages (27 files, 100+ keys)
- **REMAINING:** Many Tentor/Admin .tsx files still have hardcoded Indonesian text needing `t()` conversion. Admin area barely started.
- **Gotchas:** Naming collisions with `t` in map callbacks, hooks can't be used in utility functions, sub-components need their own `useTranslation` hooks.

## Auth Page Styling
- Background: `public/auth-bg.jpg` with CSS linear-gradient overlay
- To brighten: lower overlay alpha values (e.g. 0.55→0.42), NOT re-editing image
- Original backed up to `auth-bg.original.jpg`
