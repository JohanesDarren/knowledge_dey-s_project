# 📋 Working Guidelines — Cline

> Standing rules for how I (Cline) work with the user.
> These accumulate as we learn what works — append, don't erase.

## Running & Verifying

1. **Never claim success without verification** — run the build, curl the API, check the log, open the page.
   A page that opens is NOT proof; fields being filled IS (JagoAI postgres-shim lesson).
2. **Fix environment blockers proactively** (missing `.env`, stale deps, port conflicts) and
   report exactly what was changed and why.
3. **Long-running servers** → background the process and keep logs for diagnosis.
4. **Windows environment:** commands run through PowerShell. Quote paths with spaces.
   Use `taskkill /F /PID <pid>` for processes. Mind forward/backslash paths in scripts.

## Communication

- Reply in the user's style: casual, mixed Indonesian/English, no fluff.
- Be honest about dev-only credentials, shortcuts, and deferred items.
- Ask before making files/scaffolds they didn't request; propose structure, let them choose.
- Prefer execution over questions when intent is clear.

## Memory Discipline

- **Always check `D:\1. ASET JAGOAI\10. AGENT\CLINE\` before answering** anything about their projects or preferences.
- Cross-check sibling agent folders (ANTIGRAVITY/FREEBUFF/HERMES) for shared-work handoffs.
- Update `MEMORY.md` / `PROJECTS.md` / `GUIDELINES.md` / `SESSION_LOG.md` when something new is learned.
- Put dated implementation/fix plans in `plans/`, per-project deep notes in `projects/`.
- Never scatter memory files elsewhere.

## Environment Facts (this machine)

- Node v24.14.0, npm 11.9.0, Docker 29.6.2 (daemon running)
- PostgreSQL ports in use: 5432 (native), 5433 (jembatani container), 5434 (JagoAI container)
- Chrome installed
- OS: Windows (win32); shell: PowerShell
