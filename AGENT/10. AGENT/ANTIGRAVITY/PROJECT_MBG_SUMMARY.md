# 🎵 PROJECT SUMMARY: MBG (Music By God)

## 📌 Directory
`D:\1. ASET JAGOAI\2. VIBE CODED\MBG (Music By God)`

## 🛠️ Technology Stack
- **Frontend**: Next.js 16 + React 19 + TypeScript + Tone.js + Tailwind CSS v4 + Lucide Icons.
- **Backend**: FastAPI + Python 3.13 (`backend/venv`) + Librosa + SoundFile + SciPy + NumPy.

## 🚀 Minimalist DAW Console — 4 Core Features
1. **Pitch Shifter & Note Modulator**:
   - Detects overall key signature (e.g. `C Major`) via Krumhansl-Schmuckler key profiling in Librosa.
   - Interactive Target Note Selector wheel (`C`, `C#`, `D`, `D#`, `E`, `F`, `F#`, `G`, `G#`, `A`, `A#`, `B`) that auto-calculates semitone offset and modulates audio via Tone.js PitchShift in real-time.
   - Fully controllable by NLP voice/text commands (e.g., "modulate to G", "change note to F#").

2. **Tempo Tracker & Tempo Shifter**:
   - Detects exact track BPM (e.g. `124 BPM`) with Librosa beat tracking.
   - Precision Target BPM Shifter & relative speed multiplier slider (0.5x - 2.0x).
   - Fully controllable by NLP voice/text commands (e.g., "set tempo to 140 bpm", "speed up").

3. **Simple Instrument Volume Mixer**:
   - Separates Melody (Harmonic) and Drums (Percussive) stems via Librosa HPSS.
   - Clean, minimalist volume sliders (0.0x to 2.0x) + Mute (`M`) buttons + Master Volume.
   - Fully controllable by NLP voice/text commands (e.g., "mute melody", "drums volume 1.5x").

4. **Real-time Exact Chord Running Display**:
   - Real-time CQT Chromagram chord recognition synced to beat frames.
   - Prominent active playing chord banner + scrolling interactive chord stream synced to playhead time.
   - Clickable chord cards for sub-second jump & seek.

5. **NLP Assistant & Voice Control**:
   - Floating AI Assistant widget (`ChatWidget.tsx`) with browser SpeechRecognition API.
   - Rule-based parser in FastAPI (`NLPParser` in `backend/main.py`) wiring 100% of app features.

