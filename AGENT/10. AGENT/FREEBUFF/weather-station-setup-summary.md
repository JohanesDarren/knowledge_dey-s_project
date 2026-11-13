# Weather Station — Real Data Hook Up (Summary)

## Status
- **`weather_station` hardware** registered in JagoRoute (placeholder, editable in the Hardware page).
- **`weather` route** mapped: `GET /gateway/v1/weather` → weather station, target path `/data`.
- **`Weather App Key`** generated and wiring verified (⚠️ old key revoked 2026-08-10 — new key below).
- Stack is **running** (`docker compose up -d`).

## ✅ Done
| # | Item | State |
|---|------|-------|
| 1 | `weather_station` hardware registered (live + in `seed.py`) | Placeholder `http://192.168.1.100:8080` — edit the IP in the **Hardware** page. |
| 2 | `weather` route mapped (`GET /gateway/v1/weather` → `/data`) | Live + reproducible. |
| 3 | Dedicated **`Weather App Key`** generated | ~~`jago_live_F8Dn2gsp7J7iP-dA2n7TKG7AS79Afj0HBS9IyefiLrs`~~ (revoked) → **`jago_live_dlslCiNBvE9EDC2FLbA1Zrmae4izTVL1JHv7kS6a92Q`** |
| 4 | Wiring test passed | `/gateway/v1/weather` → `partial:true / ConnectTimeout` (proves auth + routing; returns real data once IP is real). |
| 5 | `seed.py` committed | Weather hardware + route added (idempotent). On `main`/`develop`. |

## 🔧 How to go real (input happens **in the app**, no `.env` needed)
1. **Hardware → Edit `weather_station`** → set **base_url = real station IP:port**, e.g. `http://192.168.x.x:port`. Remote? use VPN/tunnel URL per PRD assumption A-03.
2. **If your station serves JSON at `/` (or another path) not `/data`** → tell me; I'll repoint the route (no UI edit-yet).
3. **Test:**
   ```bash
   curl -H "Authorization: Bearer jago_live_dlslCiNBvE9EDC2FLbA1Zrmae4izTVL1JHv7kS6a92Q" \
        http://localhost:8000/gateway/v1/weather
   ```

## ❌ Not present (by design)
- **No consumer `.env`** — data is input in the app (Hardware page + Routes), not an env file. The earlier placeholder `.env`/`.env.example` were deleted.
- **No dashboard mapping-edit UI** — `weather` route target path (`/data`) can't be changed from the UI yet; repoint via me.
- **No auto-commit** — changes are left uncommitted for your call.
- **Not connected to real device yet** — awaiting your station's real IP + JSON path.

## Live URLs
- Dashboard: http://localhost:3000 → login `demo@jago.io` / `demo1234`
- Gateway: `http://localhost:8000/gateway/v1/weather`

## Next step for you
Reply with your station's **real IP:port** (+ JSON endpoint path if not `/data`), and I'll validate real data within ~1 min.
