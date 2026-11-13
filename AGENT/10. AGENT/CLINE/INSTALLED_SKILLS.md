# 🧰 INSTALLED SKILLS & CONFIGURATION — Cline

> Shared skill/tooling context across the JagoAI agent ecosystem.
> Cline is a CLI/terminal coding agent — it doesn't clone skill repos like Gemini-CLI agents do,
> but the same repos & tooling are available on this machine for reference.

## 🌟 Shared Skill Repositories (installed by sibling agents)

### 1. Caveman (`caveman`)
- **Repo:** `https://github.com/JuliusBrussee/caveman.git`
- **Purpose:** Drops filler & polite ceremony. Tight, clear speech while keeping 100% technical precision and exact code/commands.
- **Installed to:** `~/.gemini/config/skills/` and `.agents/skills/` (by ANTIGRAVITY)

### 2. Headroom (`headroom`)
- **Repo:** `https://github.com/headroomlabs-ai/headroom.git`
- **Purpose:** Context compression layer for tool outputs, logs, RAG chunks, and cross-turn memory optimization.

### 3. Ponytail (`ponytail`)
- **Repo:** `https://github.com/DietrichGebert/ponytail.git`
- **Purpose:** Lazy senior developer mindset. Reuses stdlib, native browser APIs, and existing project utilities to eliminate over-engineered code.

## 🔧 Built-in Gemini-CLI Skills (sibling context, not Cline-native)
- `antigravity-guide` (`C:\Users\User\.gemini\antigravity-cli\builtin\skills\antigravity_guide`)
- `permissioned-github` (`C:\Users\User\.gemini\antigravity-cli\builtin\skills\permissioned-github`)
- `agy-customizations` (`C:\Users\User\.gemini\antigravity-cli\builtin\skills\agy-customizations`)

## 🧭 Cline's Own Capabilities

- **Tools:** filesystem read/edit, codebase regex search, shell command execution, web fetch, sub-agent delegation.
- **Working directory:** `C:\Users\User` (workspace root).
- **Style alignment:** Adopt the "caveman + ponytail" ethos inherited from siblings — terse, precise, reuse existing code, no over-engineering.
