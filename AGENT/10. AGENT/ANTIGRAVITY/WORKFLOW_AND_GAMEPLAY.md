# 🎯 ANTIGRAVITY AGENT WORKFLOW & GAMEPLAY

## 1. Operating Rules & Core Philosophy
- **Concise & Direct (Caveman)**: Mouth small, brain big. Skip fluff & filler. Give byte-for-byte exact code, commands, and actionable results.
- **Minimal Over-Engineering (Ponytail)**: Use native platform features, stdlib, and existing codebase utilities first. Write clean, necessary, 100% safe code.
- **Context & Token Efficiency (Headroom)**: Compress logs and keep memory structured and high-density.

## 2. Main Active Project: MBG (Music By God)
- **Location**: `D:\1. ASET JAGOAI\2. VIBE CODED\MBG (Music By God)`
- **Frontend Port**: `3001` (`npm run dev`)
- **Backend Port**: `8000` (`uvicorn main:app --reload --port 8000` using `backend/venv`)

## 3. UI/UX Design System Standard
- **Theme**: Dark Sci-Fi Studio DAW Workspace (`#060812` obsidian theme).
- **Accents**: Electric Cyan (`#06b6d4`), Neon Violet (`#8b5cf6`), Emerald (`#10b981`), Gold (`#f59e0b`).
- **Panels**: Glassmorphism with thin white/glow borders (`glass-panel`).
- **Widgets**: Real-time Web Audio Canvas Spectrum, Interactive Piano Keyboard chord visualizer, Dual-channel stem mixer faders, circular metric gauges, floating voice AI assistant.

## 4. Local Machine Learning NLP Engine & Model
- **Databaseless Architecture**: Zero database required. On-the-fly memory processing.
- **Local Model Training Script**: `backend/train_nlp.py` trains a TF-IDF + LogisticRegression NLP model (`models/nlp_model.joblib`) for sub-millisecond intent classification.
- **Executed Intents**:
  - `modulate_key` ("modulate to G", "change note to F#")
  - `set_target_bpm` ("set tempo to 140 bpm", "target tempo 120")
  - `pitch_up` / `pitch_down` / `reset_pitch`
  - `set_stem_volume` / `set_stem_mute`
  - `process_hpss` ("separate stems")
  - `process_chords` ("detect chords")
  - `toggle_play` / `seek_zero` / `seek_time`
