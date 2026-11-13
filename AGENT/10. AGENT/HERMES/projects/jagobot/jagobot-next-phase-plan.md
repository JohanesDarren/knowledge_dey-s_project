# JagoBot — Next Phase Plan

> Companion to `RESEARCH_SUMMARY.md` (current-state architecture). Updated 2026-08-08 after a full planning conversation covering LLM provider, messaging integration, payments, and deployment. Hand this to the dev agent alongside the research summary for full context.

---

## 1. Swap LLM Provider: Gemini → 9router (team's hosted router)

- Replace `@google/generative-ai` usage in `jagobot-backend/src/lib/gemini.ts` with an OpenAI-compatible client pointed at the 9router base URL. Chat completions in `chatController.ts` / `integrasiController.ts` should be a near-drop-in swap.
- **Embeddings are the risk, not chat.** Before assuming `generateEmbedding()` works the same way:
  - Confirm 9router exposes a dedicated `/embeddings` endpoint (some routers only proxy chat completions). **Still unconfirmed — check with the team before starting this section.**
  - If the new embedding model has a different provider/dimension than Gemini's, **every existing `DocumentChunk.embedding` row must be regenerated**. Old and new vectors are not compatible inside `match_document_chunks()` — this is a one-time migration, not automatic.
- **Free-tier models are a reliability risk for a customer-facing product.** Don't hardcode a single free model. Build a fallback chain (free model primary, paid model fallback on error/429/timeout) so a bot doesn't go silent mid-conversation for a paying customer.
- API key handling follows the same pattern as the current `GEMINI_API_KEY` — injected via env, never hardcoded or committed.

## 2. Messaging Bot: Hermes Agent Integration

- Confirmed: **Hermes Agent** (Nous Research's open-source agent framework with a built-in messaging gateway to WhatsApp/Telegram/Discord/Slack/etc.) — not just a Hermes model called via API.
- **Target skill set** (matched to what's already proven working in a reference single-bot deployment): conversational chat, image/picture vision, data analysis. Vision is a good fit for UMKM use cases (reading product photos, receipts/invoices sent in chat). Data analysis pairs naturally with the spreadsheet write tool in Section 4.
- **Likely one Hermes Agent instance per customer bot**, not one shared instance for all tenants — each UMKM business needs its own WhatsApp/Telegram identity.
- This needs a **new orchestration layer** to spin up, configure, and tear down per-bot Hermes Agent instances/processes. It is not a webhook route bolt-on to the existing Express app.
- **Keep the existing RAG pipeline as source of truth.** Register the current knowledge-search logic as a custom tool Hermes Agent calls, rather than migrating knowledge base storage into Hermes's own memory system.
- **Recommendation: pilot on one test bot end-to-end before building the multi-tenant orchestration layer.**

### WhatsApp channel — confirmed approach: unofficial automation (for now)
- Decision: WhatsApp integration will use unofficial automation on a regular number (not an official Meta-verified BSP), matching a reference deployment that has run stably as a single low-volume personal bot.
- **Important distinction to keep in mind:** a single personal bot running fine is not the same risk profile as JagoBot running the same automation across dozens/hundreds of customer numbers simultaneously. Platform-scale, identical-fingerprint automation is exactly what ban-detection systems look for. Treat the reference bot's uptime as reassuring, not as proof the scaled version is equally safe.
- Mitigations to build before launch, not after an incident:
  - Disclose the risk in whatever terms/agreement customers accept (brief, plain language).
  - Avoid bot-like send patterns — add a small artificial delay before replies, avoid bulk/broadcast-style sending.
  - Position Telegram (see below) as the "safe" channel and WhatsApp as the higher-reach option with a caveat, in how the two are marketed to customers.
- **Future migration path to official WhatsApp** (not urgent now, but worth knowing):
  - No subscription fee to Meta itself — official WhatsApp Business API is pay-per-message, not flat-rate.
  - **Big upcoming change: from October 1, 2026, Meta starts charging for service replies within the previously-free 24-hour customer-service window** — this is JagoBot's core traffic pattern (customer asks, bot answers), so it directly affects unit economics once on the official API.
  - Multi-tenant SaaS platforms don't integrate directly with Meta — realistic path is partnering with a Business Solution Provider (360dialog, Twilio, Gupshup, Wati globally; Qiscus, Mekari Qontak in Indonesia).
  - Meta's Embedded Signup lets each customer connect their own WhatsApp Business Account in minutes without needing full business verification upfront — but **JagoBot itself is capped at onboarding 10 new customers per rolling 7-day window until JagoBot completes its own Business Verification + App Review**, after which the cap rises to 200/week. This ties directly to the company registration blocker in Section 6.

### Telegram channel — lower risk, priced accordingly
- Telegram's Bot API is official, free, and doesn't require business verification or per-message billing — genuinely lower risk than WhatsApp, which is the correct reasoning behind pricing it lower. No disclosure/mitigation burden needed for this channel.

## 3. Payment: Manual Admin Dashboard (stopgap until official PG is approved)

Pricing structure from the team's proposal (confirm exact figures before building):
- **Setup fee (one-time):** Rp349,000 — includes WhatsApp + spreadsheet integration, 2 weeks of support, tax excluded
- **WhatsApp add-on:** Rp139,000/month, or ~Rp1,390,000/year (10 months' price for 12)
- **Telegram add-on:** Rp95,999 — **billing period (monthly vs annual) still needs confirming**
- **Billing model:** subscription-based, metered by daily/weekly/monthly token quotas rather than unlimited usage — this is the right model given official WhatsApp's move to per-message pricing (Section 2)

Schema implications:
- Model needs multiple plan dimensions (base setup fee + WA add-on + Telegram add-on), not a single flat subscription type
- Needs a usage-metering system (token counting per bot, reset on daily/weekly/monthly cycle, enforcement when a tier's quota is hit) — not just an active/inactive subscription flag
- User-facing: upload transfer proof (bank transfer / QRIS screenshot)
- Admin-facing: list of pending payment claims, manual "confirm" action that activates subscription + sets expiry
- Self-contained — no dependency on Sections 1 or 2, can be built in parallel

## 4. New Feature: Spreadsheet Integration (client-driven request)

- Originated from a specific prospective client's need, not (yet) a generic platform feature — confirm whether this becomes a standard offering or stays client-specific before advertising it broadly.
- **Scope confirmed: both read and write.**
  - **Read:** extend the existing upload/ingestion pipeline (parse → chunk → embed) to pull from a live spreadsheet instead of a static upload. MVP: scheduled polling (e.g. every few hours) rather than real-time push notifications.
  - **Write:** implement as an agent tool call (e.g. `log_order(customer_name, product, qty, notes)`) that Hermes Agent invokes when it recognizes an order/lead in conversation, rather than a separate bolt-on writer. Reuses the same tool-calling infrastructure being built for Section 2.
- **Assumption: Google Sheets, not Excel/OneDrive** — more likely fit for a UMKM client without enterprise Microsoft accounts. Confirm with the client.
- Requires a new OAuth flow — client grants JagoBot scoped access (spreadsheets only, not full Drive) via Google's consent screen, token stored securely per bot.
- Design around Google Sheets API usage quotas — batch/debounce writes rather than one API call per chat message.

## 5. Deployment Migration: Vercel → Self-hosted (warehouse + home internet + NAS)

- **Confirmed:** hosted from the team's warehouse on a home/residential-class internet connection.
- **Recommended approach: a tunnel service (Cloudflare Tunnel or Tailscale Funnel) rather than manual port-forwarding + DDNS + self-managed TLS:**
  - No inbound ports need opening on the router — avoids CGNAT and ISP port-blocking, the most common home-hosting failure mode.
  - Automatic HTTPS handled at the edge — skips the reverse-proxy-plus-certbot setup.
  - The warehouse's real IP is never exposed publicly.
  - Only needs one small outbound connector process running on the server.
- **Containerize with restart policies** — Docker Compose (or PM2) so the backend, frontend, and each per-bot Hermes Agent instance restart automatically on crash or reboot.
- **Confirm where the database lives** — Postgres/pgvector staying on Supabase is still recommended, to avoid stacking self-hosted DB duties on top of everything else changing.
- **Use the NAS for files and backups, not live DB storage** — good fit for uploaded PDFs/DOCX and nightly DB dumps; don't put Postgres's live data directory on a network-mounted NAS volume.
- **Power and connection reality check:** warehouse power/internet will go down more than a data center would. A basic UPS for the server is cheap insurance. Set uptime expectations with customers accordingly (in whatever agreement they sign) rather than promising data-center-grade uptime. Also worth confirming the warehouse's ISP plan is business-class rather than residential, since some residential terms technically restrict server hosting (enforcement against small-scale use is rare in practice, but worth knowing).
- **Harden the box** — firewall allowing only needed ports, fail2ban or similar, NAS admin panel kept off the public-facing network entirely.
- **Set up and test backups** — automated Postgres dumps + file snapshots to the NAS, and actually perform a test restore.
- **Add monitoring** — self-hosted Uptime Kuma or UptimeRobot, plus basic log aggregation.

## 6. Company Registration — cross-cutting blocker

This single piece of paperwork blocks two separate things, which raises its priority:
1. Getting a real payment gateway (already known)
2. Scaling official WhatsApp past 10 new customers/week (Section 2) — the 200/week tier requires JagoBot's own Meta Business Verification + App Review, which needs the same registered entity

Recommendation: don't block launch on this (both the manual payment dashboard and unofficial WhatsApp are reasonable stopgaps), but treat it as higher priority than "someday" — it unlocks two roadmap items at once.

---

## Suggested Build Order

1. **9router swap** — foundational; everything else depends on the LLM/embedding layer being settled. First confirm the embeddings endpoint question.
2. **Deployment migration groundwork** — Cloudflare Tunnel setup, containerization. Needed before Hermes Agent can run persistently.
3. **Manual payment dashboard** — self-contained, unlocks revenue, can slot in anywhere.
4. **Hermes Agent pilot** — one bot end-to-end (chat + vision + data analysis skills), WhatsApp disclosure copy written before going live, then evaluate before full multi-tenant rollout.
5. **Spreadsheet integration** — read side first (extends existing ingestion pipeline), write side once the agent tool-calling pattern from the Hermes pilot is proven out.
6. **Company registration** — pursue in parallel with the above; unlocks payment gateway + official WhatsApp scaling once done.

## Open Questions (confirm before implementation)

- [ ] Does 9router expose a dedicated `/embeddings` endpoint, and if so, which model(s) and vector dimension?
- [ ] Does the database (Supabase Postgres/pgvector) stay as-is, or move to the self-hosted setup too?
- [ ] Telegram add-on price (Rp95,999) — monthly or annual?
- [ ] Is the spreadsheet integration Google Sheets or Excel/OneDrive for this client?
- [ ] Does spreadsheet integration become a standard offering across all customers, or stay scoped to this one client for now?
- [ ] Confirmed target platforms for Hermes Agent gateway — WhatsApp + Telegram + Discord, or a subset to start?
