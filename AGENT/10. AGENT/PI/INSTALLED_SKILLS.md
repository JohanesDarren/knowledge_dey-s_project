# INSTALLED SKILLS & CONFIGURATION — pi

> Shared skill/tooling context for the pi agent (Hermes profile).

## Runtime
- **Agent:** Hermes Agent v0.20.0 (`hermes -p pi`)
- **Home:** `C:\Users\User\AppData\Local\hermes\profiles\pi\`
- **Skills:** cloned from `default` profile at creation (2026-09-09) — includes the standard
  skill library (hermes-agent, github workflows, caveman/ponytail family, docx/xlsx/pdf, etc.)
  under `C:\Users\User\AppData\Local\hermes\profiles\pi\skills\`.

## Provider / Model
- `cmc/zai-org/GLM-5.2` via custom base `http://localhost:20128/v1`
- Auth: `HERMES_CUSTOM_LOCALHOST_20128_API_KEY` in the profile `.env`

## Shared Ecosystem Context
- The JagoAI agent ecosystem (ANTIGRAVITY, CLINE, FREEBUFF, HERMES, PI) shares:
  - Caveman / Ponytail / Headroom ethos (skill repos installed by sibling agents).
  - The `D:\1. ASET JAGOAI\` workspace structure.
- pi's memory-core folder: `D:\1. ASET JAGOAI\10. AGENT\PI\`