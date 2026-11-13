# autocashier_kasir (POS with Computer Vision)

**Path:** `D:\1. ASET JAGOAI\2. VIBE CODED\autocashier_kasir`
**Status:** ⚪ PAUSED
**Last Commit:** `2c131f0 nyobain benerin scanner` (3 months ago)
**Uncommitted:** 3 files

## Tech Stack
- **Frontend:** React + Vite + Tailwind v4
- **Backend:** Express
- **CV/ML:** @mediapipe/tasks-vision, @tensorflow-models/coco-ssd, @tensorflow/tfjs
- **AI:** @google/genai
- **DB:** better-sqlite3, @supabase/supabase-js
- **Auth:** bcryptjs
- **CV Models:** YOLO-World (in `YOLO-World-master/`), DinoV2 (download_dinov2.py)

## Structure
- `src/` — Frontend
- `public/` — Static assets
- `scratch/` — Experimental code
- `tmp_admin/` — Temp admin files
- `YOLO-World-master/` — YOLO object detection model

## Scripts
- `npm run dev` — Dev
- `npm run start` — Start production
- `npm run build` — Production build
- `npm run lint` — TypeScript check

## Purpose
Cashier/POS system with computer vision scanner for automatic product detection.
