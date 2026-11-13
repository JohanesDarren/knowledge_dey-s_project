# Session Log

> Running log of what pi worked on, organized by date.
> Append new entries at the top.

---

## 2026-09-09 (Initial Setup)

**Actions:**
- Created Hermes profile `pi` (cloned from default: config, .env, SOUL.md, skills)
- Verified provider: `cmc/zai-org/GLM-5.2` @ `http://localhost:20128/v1`, same key as default
- Smoke test passed: one-shot query returned `PI-ONLINE OK`
- Created this memory-core folder with full setup docs (INDEX.md, MEMORY.md, GUIDELINES.md, INSTALLED_SKILLS.md)

**Running pi:**
- `hermes -p pi chat` (interactive)
- `hermes -p pi chat -q "..."` (one-shot)
- Note: `pi` alias NOT created — conflicts with npm package `pi` on PATH