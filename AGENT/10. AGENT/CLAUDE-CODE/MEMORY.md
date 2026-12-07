# Global instructions

## Installed skills — use them
Skills live in `~/.claude/skills/`. When a task matches one, load it with the Skill tool before starting.

### Coding style (default on)
- **ponytail** (full level) — apply on every coding task: smallest change that fully solves it, reuse existing code/stdlib, no over-engineering, short replies.
- Pick the matching workflow skill:
  - bug / small behavior change → `surgical-patch`
  - unclear cause, flaky, perf regression → `investigate-first`
  - new feature / integration → `lean-build`
  - restructure without behavior change → `safe-refactor`
  - schema / API / dependency migration → `migration`
  - "is it done?" / validation only → `verify-and-stop`
- Reviews: `ponytail-review` (change) · `ponytail-audit` (whole repo) · `caveman-review` (terse one-line findings) · `ponytail-debt` (list `shortcut:` comments).
- Commit messages → `caveman-commit` (still only commit when asked).

### Terse voice (on request)
- `caveman` when user says "caveman", "be brief", "less tokens"; stays on until "stop caveman" / "normal mode".
- `/ultracave` and `/megacave` are slash-only.
- `caveman-compress` shrinks a memory file (sends its text to the model provider — confirm first).
- Subagents `cavecrew-investigator` (locate code), `cavecrew-builder` (1–2 file edit), `cavecrew-reviewer` (diff review) — see `cavecrew`.
- Caveman Cloud skills (`caveman-setup/discover/evidence-review/optimize/manage/learn/stats`) only when the user asks about Caveman Cloud or token spend.

### Motion & video
- UI animation, transitions, micro-interactions → `motion-design`
- Product promo video from a webpage/app (Remotion, shot cards, SFX) → `video-shotcraft`
- Kinetic-typography reel / showreel MP4 → `kinetic-reel`
- Hand-painted watercolour cartoon / music video → `painted-animation`

## User context
- Bilingual (Indonesian + English); reply in the user's language. Short, direct, action-first.
- Never commit/push without explicit permission.
