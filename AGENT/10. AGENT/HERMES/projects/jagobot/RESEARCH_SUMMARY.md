# JagoBot - Project Research Summary

> Deep research on JagoBot workspace at `D:\1. ASET JAGOAI\2. VIBE CODED\JagoBot`
> Last updated: 2026-08-07

---

## What is JagoBot?

An **AI-powered chatbot platform for Indonesian UMKM** (small/medium businesses). SaaS model where business owners create, train, and deploy AI chatbots that answer customer questions based on their own knowledge base (product catalogs, pricing, store hours, etc.).

Part of the **JagoAI ecosystem** (alongside JagoNota, JagoCV).

---

## Tech Stack

### Frontend
- React 19 + Vite + TypeScript
- Tailwind CSS 4 (with motion/framer animations)
- React Router 7
- Recharts for analytics charts
- Lucide React icons
- Axios for HTTP requests

### Backend (jagobot-backend/)
- Express.js + TypeScript
- Prisma ORM
- PostgreSQL with pgvector (hosted on Supabase)
- Google Gemini 2.5 Flash (LLM via @google/generative-ai SDK)
- JWT authentication (bcryptjs + jsonwebtoken)
- File processing: pdf-parse-fork, mammoth (DOCX)
- Langchain RecursiveCharacterTextSplitter for chunking
- Multer for file upload (memory storage for Vercel)

---

## Architecture

```
Frontend (port 3000)  <-->  Backend Express (port 5000)  <-->  PostgreSQL (Supabase)
                                                                  + pgvector embeddings
                                                              Google Gemini AI
```

Two separate dev servers:
- `npm run dev` (root) -> Vite frontend on :3000
- `npm run dev` (jagobot-backend/) -> Express API on :5000

---

## Core Features Implemented

### 1. Authentication
- Login, Register, Forgot Password, Reset Password
- JWT-based auth with bcrypt password hashing
- Token stored in localStorage, injected via Axios interceptor

### 2. Multi-Project Bot System (last major feature built)
- Users can create multiple bot projects (e.g., "Kpopmerch", "Warung Berkah")
- Each bot has **isolated knowledge base** and **isolated chat history**
- Project switcher dropdown in navbar
- `activeBotId` stored in localStorage as the source of truth
- Create bot modal with auto page-reload after creation
- Backend enforces ownership: queries filtered by `userId` from JWT

### 3. Knowledge Base (RAG System)
- Upload PDF/DOCX files -> extracted, chunked (500 chars, 50 overlap), embedded via Gemini
- Manual text input with full CRUD (create, read, update, delete)
- Vector similarity search using pgvector's `match_document_chunks()` function
- Each knowledge entry scoped to a specific bot via `botId` foreign key
- Unique constraint `@@unique([botId, nama_sumber])` prevents duplicates per bot
- Status tracking: processing -> ready

### 4. Chatbot Playground
- Live testing interface to chat with your bot
- RAG pipeline: user query -> generate embedding -> vector similarity search -> top 5 chunks -> Gemini prompt with context
- Bot personality & custom instructions injected into system prompt
- Chat logs saved with response time tracking (ms)
- Rate-limit retry logic (429 handling with exponential backoff)

### 5. Bot Personality & Settings
- Configurable personality/gaya bahasa (Ramah, Formal, Casual, Ceria, etc.)
- Custom system instructions (special rules for the bot)
- Per-bot settings stored in database
- Ownership verified before updates

### 6. Dashboard Analytics
- Stat cards: total chat, new customers, conversion rate, avg response time
- Trend indicators (up/down arrows with percentages)
- Area chart (Recharts) for weekly/monthly chat activity
- Top FAQ list from chat logs
- Auto-refresh every 30 seconds
- Period filter: bulan ini / minggu ini

### 7. Integration Settings
- **Website Widget**: generates embeddable `<script>` snippet with bot-id data attribute
- Copy-to-clipboard with visual feedback
- Modal with installation instructions (paste before `</body>`)
- **WhatsApp Business API**: UI exists, not yet wired to backend
- **Telegram/Discord**: placeholder cards (coming soon)

### 8. Public Chat Widget (integrasiController)
- Unauthenticated endpoint for public website widgets
- Same RAG pipeline but without JWT requirement
- Saves chat logs with platform = "widget_web"
- Serves static widget JS file (`/public/widget/jagobot.js`)

### 9. User Profile
- Edit: full name, email, store name, WhatsApp number, address
- Avatar upload (multipart)
- Account deletion

---

## Database Schema (Prisma)

```
User
  id, email, password, nama_toko, nama_lengkap, whatsapp, alamat, avatarUrl
  -> has many Bot

Bot
  id, userId, nama_bot, personality, whatsapp_linked, instructions
  -> belongs to User
  -> has many KnowledgeBase
  -> has many ChatLog

KnowledgeBase
  id, botId, nama_sumber, file_path, status, isi_teks, tipe_sumber (file/text)
  -> belongs to Bot
  -> has many DocumentChunk
  @@unique([botId, nama_sumber])

DocumentChunk
  id, knowledgeBaseId, content, embedding (pgvector)
  -> belongs to KnowledgeBase

ChatLog
  id, botId, userMessage, aiResponse, platform, response_time_ms, createdAt
  -> belongs to Bot
```

---

## API Routes (Backend)

| Prefix | Endpoints |
|--------|-----------|
| `/api/auth/*` | POST /login, /register, /forgot-password, /reset-password |
| `/api/dashboard/*` | GET /stats, /analytics, /user-bots, /active-bot; POST /create-bot |
| `/api/chat/*` | POST /send (authenticated chat) |
| `/api/knowledge/*` | GET /list, /:id; POST /upload, /manual; PUT /:id; DELETE /:id |
| `/api/bot/*` | GET /profile; PATCH /settings |
| `/api/user/*` | GET /profile; PUT /profile; POST /avatar; DELETE /account |
| `/api/public/*` | POST /chat (unauthenticated widget chat) |

All authenticated routes use `verifyToken` middleware (JWT from Authorization header).

---

## File Structure

```
JagoBot/
  src/                                   # Frontend
    App.tsx                              # Router (13 routes)
    main.tsx                             # Entry point
    index.css                            # Tailwind + custom styles
    pages/
      LandingPage.tsx                    # Marketing landing with pricing, features, how-it-works
      LoginPage.tsx
      RegisterPage.tsx
      ForgotPasswordPage.tsx
      ResetPasswordPage.tsx
      DashboardHome.tsx                  # Stats cards, chart, top FAQ
      KnowledgeBase.tsx                  # Upload/manage knowledge per bot
      CustomPersonality.tsx              # Bot personality & instructions
      ChatbotPlayground.tsx              # Live chat testing
      IntegrationSettings.tsx            # Widget code, WhatsApp, etc.
      AnalyticsDashboard.tsx             # Detailed analytics
      ProfilePage.tsx                    # User profile CRUD
      NotificationsPage.tsx
    components/
      DashboardLayout.tsx                # Sidebar + navbar + project switcher + create modal
      FloatingKnowledgePanel.tsx         # Floating panel for quick KB actions
      Logo.tsx                           # JagoBot logo component
    hooks/
      useTheme.tsx                       # Dark/light theme provider
    lib/
      api.ts                             # All API calls (axios instance + functions)
      utils.ts                           # cn() utility

  jagobot-backend/
    server.ts                            # Express entry point
    seeder.ts                            # Dummy chat log seeder
    prisma/schema.prisma                 # Database schema
    src/
      controllers/
        authController.ts                # Login, register, forgot/reset password
        botController.ts                 # Bot profile, settings update
        chatController.ts                # Authenticated chat with RAG
        dashboard.controller.ts          # Create bot, user bots, active bot
        dashboardController.ts           # Stats, analytics
        integrasiController.ts           # Public widget chat
        knowledgeController.ts           # KB CRUD, file upload, text ingest, embeddings
        userController.ts                # User profile CRUD, avatar
      routes/
        authRoutes.ts
        botRoutes.ts
        chatRoutes.ts
        dashboardRoutes.ts
        integrasiRoutes.ts
        knowledgeRoutes.ts
        userRoutes.ts
      middleware/
        authMiddleware.ts                # JWT verifyToken
        upload.ts                        # Multer memory storage (Vercel-compatible)
      lib/
        prisma.ts                        # PrismaClient singleton
        gemini.ts                        # generateEmbedding() via Gemini
        textSplitter.ts                  # Langchain splitter helper
    uploads/                             # Uploaded files (PDF, DOCX, images)
```

---

## Key Technical Details

### RAG Pipeline
1. User sends message with `botId`
2. Backend fetches all `ready` KnowledgeBase entries for that bot
3. Generates embedding for the query via Gemini
4. Runs pgvector similarity search: `match_document_chunks(queryVector, threshold=0.2, limit=5, kbId)`
5. Takes top 5 most relevant chunks
6. Constructs system prompt: identity + personality + instructions + context chunks
7. Calls Gemini 2.5 Flash with temperature 0.4
8. Saves ChatLog with response time
9. Returns AI response

### Multi-Bot Isolation
- Frontend: `localStorage.activeBotId` is the single source of truth
- Backend: All queries filtered by `botId` from request body
- Auth: JWT userId ensures users only access their own bots
- DB: Foreign keys enforce referential integrity

### Environment Variables
```
GEMINI_API_KEY      - Google Gemini API key
DATABASE_URL        - Supabase PostgreSQL connection (with pgvector)
DIRECT_URL          - Supabase direct connection (for Prisma)
SUPABASE_URL        - Supabase project URL
SUPABASE_ANON_KEY   - Supabase anon key
VITE_API_URL        - Frontend: backend URL (defaults to http://localhost:5000)
APP_URL             - App hosting URL (for self-referential links)
PORT                - Backend port (default 5000)
NODE_ENV            - development / production
```

---

## Deployment

- Configured for **Vercel** serverless deployment
- `vercel.json` in both root and jagobot-backend/ for routing
- Express app exported for serverless (not `app.listen` in production)
- Multer uses memory storage (no filesystem in serverless)
- BASE_URL auto-detects via `import.meta.env.VITE_API_URL` or `import.meta.env.PROD`

---

## Git History (last 20 commits)

Recent work focused on:
- Gemini model switches (gemini-2.5-flash)
- Vercel deployment fixes (routing, serverless, static files)
- Environment URL configuration (VITE_API_URL, dynamic BASE_URL)
- Widget backend URL auto-detection
- Multi-project bot system (the last major feature)

---

## Current Status

### Done
- Full authentication system (JWT)
- Multi-project bot management with isolation
- RAG knowledge pipeline (PDF/DOCX/text -> chunks -> embeddings -> vector search)
- Chat with Gemini AI + personality + custom instructions
- Dashboard with real-time analytics
- Website widget integration (embeddable script)
- Public unauthenticated chat endpoint
- Dark/light theme
- User profile management (CRUD + avatar)
- Comprehensive test documentation (draft_pengujian_jagobot.md)

### Not Yet Done
- [ ] WhatsApp integration (UI exists, backend not wired)
- [ ] Telegram/Discord integrations (placeholder only)
- [ ] Payment/pricing system (pricing page is static display, no payment processing)
- [ ] Multi-admin dashboard (mentioned in Premium tier, not implemented)
- [ ] Forgot password email delivery (no email provider/SendGrid configured)
- [ ] Seeder has stale fields (uses `customer_name`, `pertanyaan`, `jawaban` but schema has `platform`, `userMessage`, `aiResponse`)
- [ ] No pagination on knowledge base list or chat logs
- [ ] No rate limiting on public chat endpoint

---

## Test Accounts (from draft_pengujian_jagobot.md)

| Email | Password | Role |
|-------|----------|------|
| admin@jagobot.com | Jagobot1234@ | USER |
| testuser@jagobot.com | TestUser1234@ | USER |

---

## Key Pitfalls / Gotchas

1. **activeBotId is a string in localStorage** but must be cast to `Number()` for API calls
2. **pgvector requires the extension** installed on Supabase; `match_document_chunks()` is a custom SQL function
3. **Gemini rate limits** (429) are handled with retry logic in chatController
4. **Vercel serverless** means no filesystem — uploads use memory storage, widget files served from `/public`
5. **Seeder is broken** — ChatLog schema changed but seeder still uses old field names
6. **Two dashboard controllers exist**: `dashboard.controller.ts` and `dashboardController.ts` — potential naming collision
