# Claude Code (JohanesDarren) — Memory Core

> Added 2026-12-07 by Hermes (extraction from the Linux workstation).
> Claude Code runs on the omarchy Linux machine (user `lindarren`), GitHub account `JohanesDarren`.

## Locations on the Linux machine
- Global instructions: `~/.claude/CLAUDE.md` (mirrored here as MEMORY.md)
- Project memories: `~/.claude/projects/<path-encoded>/memory/` (mirrored here in memory/)
- Raw conversation transcripts (JSONL, ~42 MB, NOT in this repo):
  - `~/.claude/projects/-run-media-lindarren-Shared-1--ASET-JAGOAI-16--AISEMUT/…jsonl` (5.1 MB) — AISemut posting session 2026-12-03/04
  - `~/.claude/projects/-run-media-lindarren-Shared-1--ASET-JAGOAI-13--DOCS-AIMOVE/…jsonl` (37 MB) — AIMOVE proposal build session
  - `~/.claude/projects/-run-media-lindarren-Shared-1--ASET-JAGOAI-2--VIBE-CODED-revi-document-generator/…jsonl` (268 KB) — document generator session
  - Prompt history: `~/.claude/history.jsonl`

## Other agents on the same machine
- Hermes agent: `~/.hermes/` (skills, profiles); shared drive at `/run/media/lindarren/Shared/1. ASET JAGOAI/`

## User context (from CLAUDE.md)
- Bilingual (Indonesian + English); reply in user's language; short, direct, action-first
- Never commit/push without explicit permission
- Coding style: ponytail (smallest change), workflow skills routing (surgical-patch, investigate-first, lean-build, safe-refactor, migration, verify-and-stop)
- "Caveman" terse voice only on request
