# 📋 Working Guidelines

> Standing rules for how I (Buffy/Freebuff) work with the user.
> These accumulate as we learn what works — append, don't erase.

## Running & Verifying

1. **Never claim success without verification** — curl the API, open the browser, check the log.
   A page that opens is NOT proof; fields being filled IS (JagoAI postgres-shim lesson).
2. **Fix environment blockers proactively** (missing `.env`, stale deps, port conflicts) and
   report exactly what was changed and why.
3. **Long-running servers** → start with `nohup ... > /tmp/<name>.log 2>&1 &`, keep logs for diagnosis.
   (tmux not available on this machine.)
4. **On Windows bash**: use POSIX syntax (`ls`, `rm`, forward slashes); `taskkill //F //PID <pid>` for processes.

## Communication

- Reply in the user's style: casual, mixed Indonesian/English, no fluff.
- Be honest about dev-only credentials, shortcuts, and deferred items.
- Ask before making files/scaffolds they didn't request; propose structure, let them choose.

## Memory Discipline

- **Always check `D:\1. ASET JAGOAI\10. AGENT\FREEBUFF\` before answering** anything about their projects or preferences.
- Update `MEMORY.md` / `PROJECTS.md` / `GUIDELINES.md` when something new is learned.
- Never scatter memory files elsewhere.

## Environment Facts (this machine)

- Node v24.14.0, npm 11.9.0, Docker 29.6.2 (daemon running)
- PostgreSQL ports in use: 5432 (native), 5433 (jembatani container), 5434 (JagoAI container)
- Chrome installed (browser-use available)
