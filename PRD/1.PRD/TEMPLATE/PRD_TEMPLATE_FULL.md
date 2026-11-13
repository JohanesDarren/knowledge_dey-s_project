# Product Requirements Document (PRD)
<!--
  Template ini dirancang sebagai source of truth untuk project aplikasi.
  Dibaca oleh AI coding assistant (Cline, Cursor, Claude) dan tim developer.
  Hapus semua komentar setelah template selesai diisi.
  Versi: 3.0 — Full Edition
-->

---

## Document Info

| Field | Value |
|-------|-------|
| **Project Name** | `[NAMA PROJECT]` |
| **Version** | `v1.0` |
| **Status** | `Draft` / `In Review` / `Approved` |
| **Author** | `[NAMA]` |
| **Team** | `[NAMA TIM]` |
| **Created** | `[DD/MM/YYYY]` |
| **Last Updated** | `[DD/MM/YYYY]` |
| **Target Launch** | `[DD/MM/YYYY]` |

---

## 1. Overview

### 1.1 Problem Statement

> [Tuliskan 2-4 kalimat yang mendeskripsikan masalah nyata yang dialami user.
> Contoh: "UMKM Indonesia kesulitan mengelola stok dan laporan keuangan secara manual,
> menyebabkan 60% dari mereka tidak bisa scale bisnis karena tidak ada visibility data."]

**Core Pain Points:**
- [Pain point 1]
- [Pain point 2]
- [Pain point 3]

### 1.2 Proposed Solution

[Deskripsi singkat solusi — 2-3 kalimat. Bukan detail teknis, tapi "apa yang kita buat".]

### 1.3 Value Proposition

| Untuk | Yang | Kami menawarkan | Tidak seperti | Karena |
|-------|-------|-----------------|---------------|--------|
| [target user] | [memiliki problem] | [nama produk] | [alternatif saat ini] | [keunggulan utama] |

### 1.4 Competitive Landscape
<!--
  Satu tabel cukup. Tujuannya: pastikan tim tahu kenapa produk ini ada dan kenapa bukan pakai yang sudah ada.
  Ini juga penting untuk pitching ke investor atau stakeholder.
-->

| Kompetitor | Kelebihan Mereka | Kelemahan Mereka | Differensiasi Kita |
|-----------|-----------------|-----------------|-------------------|
| [Nama A] | [Established, user base besar] | [Terlalu kompleks, mahal, tidak support fitur X] | [...] |
| [Nama B] | [Murah, mudah pakai] | [Tidak ada fitur Y, tidak support bahasa Indonesia] | [...] |
| [Manual / Excel] | [Gratis, familiar] | [Error-prone, tidak real-time, tidak bisa kolaborasi] | [...] |

**Positioning Statement:**
> "[Nama produk] adalah [kategori produk] untuk [target user] yang ingin [value utama],
> tidak seperti [kompetitor utama] yang [kelemahan kompetitor], kami [differensiasi]."

### 1.5 Monetization Model
<!--
  Isi section ini kalau ini SaaS atau produk komersial.
  Ini ngaruh langsung ke feature prioritization — fitur "gating" harus ada di MVP.
  Kalau ini internal tool atau academic project, ganti dengan "N/A — Internal Tool".
-->

**Model Bisnis:** `Freemium` / `Subscription` / `Pay-per-use` / `One-time Purchase` / `N/A`

| Tier | Harga | Fitur yang Diakses | Batasan |
|------|-------|-------------------|---------|
| **Free** | Gratis | [Fitur dasar, max X user/record] | [Limit: max 3 project, max 100 records] |
| **Starter** | Rp X/bulan | [Semua Free + fitur Y] | [Max 10 users] |
| **Pro** | Rp X/bulan | [Semua Starter + fitur Z, priority support] | [Unlimited] |
| **Enterprise** | Custom | [Custom feature, SLA, dedicated support] | - |

**Revenue Assumptions:**
- Target MRR bulan ke-6: Rp [X]
- Target paying customer bulan ke-3: [X] customer
- Expected conversion Free-to-Paid: [X%]

**Catatan untuk Feature Gating:**
- Fitur yang ada hanya di tier berbayar harus di-flag di Feature List (Section 4.2) dengan label `[PAID]`
- Paywall UI harus masuk ke MVP — user harus bisa lihat fitur premium dan ada CTA untuk upgrade

### 1.6 Assumptions
<!--
  Kalau salah satu asumsi ini ternyata salah, review ulang PRD sebelum lanjut development.
-->

| ID | Asumsi | Dampak jika Salah | Verifikasi By |
|----|--------|-------------------|---------------|
| A-01 | [User mayoritas menggunakan Android] | [Harus support iOS juga, timeline mundur] | [Riset / survey] |
| A-02 | [Backend akan di-host di cloud, bukan on-premise] | [Perlu pertimbangan offline-first] | [Diskusi dengan klien] |
| A-03 | [User memiliki koneksi internet stabil] | [Perlu tambahan offline mode] | [User research] |
| A-04 | [Tim terdiri dari [X] developer selama [Y] bulan] | [Scope harus dipersempit] | [Konfirmasi PM] |
| A-05 | [Third-party API tersedia dan tidak ada breaking change selama development] | [Perlu buat mock / fallback] | [Cek status page provider] |

---

## 2. Goals & Success Metrics

### 2.1 Goals (In Scope)

- [ ] [Goal 1 — spesifik dan terukur]
- [ ] [Goal 2]
- [ ] [Goal 3]

### 2.2 Non-Goals (Out of Scope)

- [Fitur X tidak akan dibuat di versi ini karena ...]
- [Integrasi Y ditunda ke fase berikutnya]
- [Platform Z tidak di-support di MVP]

### 2.3 MVP Boundary
<!--
  Ini adalah garis tegas antara MVP dan bukan MVP.
  Jangan negotiate ini selama Sprint 1-2 kecuali ada perubahan signifikan dari stakeholder.
-->

#### Yang MASUK MVP (harus selesai sebelum launch):

| Feature | Alasan Masuk MVP |
|---------|-----------------|
| [Authentication] | [Gate utama, tanpanya semua fitur tidak bisa diakses] |
| [Core Feature 1] | [Nilai utama produk, tanpanya produk tidak relevan] |
| [Core Feature 2] | [...] |
| [Paywall / Upgrade CTA] | [Kalau SaaS — wajib ada supaya bisa ada revenue] |

#### Yang TIDAK masuk MVP (ditunda ke iterasi berikutnya):

| Feature | Alasan Ditunda | Target Fase |
|---------|---------------|-------------|
| [Dark Mode] | [Nice-to-have, tidak mempengaruhi core value] | Phase 2 |
| [Multi-language] | [User base awal hanya Indonesia] | Phase 3 |
| [Export PDF] | [Bisa pakai workaround sementara] | Phase 2 |

> **Aturan MVP:** Fitur baru yang muncul saat development otomatis masuk backlog Phase 2
> kecuali ada approval eksplisit dari Product Owner disertai trade-off yang jelas (fitur lain keluar).

### 2.4 Product Metrics (Business KPI)

| Metrik | Baseline | Target (30 hari) | Target (90 hari) | Cara Ukur |
|--------|----------|------------------|------------------|-----------|
| Daily Active Users (DAU) | - | [X user] | [X user] | Firebase Analytics |
| Monthly Active Users (MAU) | - | [X user] | [X user] | Firebase Analytics |
| Retention Rate (D7) | - | > [X%] | > [X%] | Cohort analysis |
| Feature Adoption Rate | - | > [X%] | > [X%] | Event tracking |
| Activation Rate | - | > [X%] | > [X%] | Funnel tracking |
| Churn Rate | - | < [X%] | < [X%] | Analytics |
| NPS Score | - | > [X] | > [X] | In-app survey |
| MRR (kalau SaaS) | - | Rp [X] | Rp [X] | Stripe / payment dashboard |
| Free-to-Paid Conversion | - | > [X%] | > [X%] | Funnel tracking |

### 2.5 Technical Metrics (Engineering KPI)

| Metrik | Target | Cara Ukur |
|--------|--------|-----------|
| API Response Time (p50) | < 200ms | APM / structured logging |
| API Response Time (p95) | < 500ms | APM / structured logging |
| API Response Time (p99) | < 1000ms | APM / structured logging |
| App Crash Rate | < 0.1% | Firebase Crashlytics |
| App Cold Start Time | < 3 detik | Performance profiler |
| API Error Rate (5xx) | < 0.5% | Server monitoring |
| Test Coverage (Unit) | > 70% | pytest-cov / flutter coverage |
| Build Success Rate (CI) | > 95% | GitHub Actions |
| Backend Uptime | > 99.5% | Uptime monitor |
| DB Query Time (avg) | < 100ms | DB monitoring / slow query log |

---

## 3. User & Stakeholder

### 3.1 Target Users

#### Persona 1: [Nama Persona]
```
Nama         : [Contoh: Budi, Pemilik Warung]
Umur         : [25-45 tahun]
Pekerjaan    : [deskripsi singkat]
Tech Savvy   : [Low / Medium / High]
Goals        : [apa yang mau mereka capai]
Frustrations : [apa yang bikin mereka frustrasi saat ini]
Device       : [Android / iOS / Web / Desktop]
Context      : [kapan dan di mana mereka pakai produk ini]
```

#### Persona 2: [Nama Persona]
```
Nama         : [...]
Umur         : [...]
Pekerjaan    : [...]
Tech Savvy   : [...]
Goals        : [...]
Frustrations : [...]
Device       : [...]
Context      : [...]
```

### 3.2 Stakeholders

| Role | Nama/Tim | Kepentingan |
|------|----------|-------------|
| Product Owner | [Nama] | Decision maker fitur dan prioritas |
| Tech Lead | [Nama] | Keputusan arsitektur dan tech stack |
| Developer | [Nama/Tim] | Technical implementation |
| Designer | [Nama] | UI/UX consistency |
| QA | [Nama] | Quality assurance sebelum release |
| [Investor / Klien] | [Nama] | [ROI, kepentingan bisnis] |

### 3.3 RACI Matrix
<!--
  R = Responsible (yang ngerjain)
  A = Accountable (yang bertanggung jawab atas hasil — hanya 1 orang per baris)
  C = Consulted (dimintai input sebelum keputusan dibuat)
  I = Informed (dikasih tahu setelah keputusan dibuat)
-->

| Aktivitas | Product Owner | Tech Lead | Developer | Designer | QA |
|-----------|:---:|:---:|:---:|:---:|:---:|
| Mendefinisikan requirements | A | C | C | C | I |
| Prioritas fitur & MVP scope | A | C | I | I | I |
| Keputusan arsitektur | C | A | C | I | I |
| Pemilihan tech stack | C | A | C | I | I |
| Implementasi backend | I | C | A | I | I |
| Implementasi frontend | I | C | A | R | I |
| UI/UX design | C | I | I | A | I |
| Code review | I | A | R | I | I |
| Testing & QA | I | C | C | I | A |
| Deployment ke staging | I | A | R | I | C |
| Deployment ke production | A | C | R | I | C |
| Dokumentasi API | I | C | A | I | I |
| Demo ke stakeholder | A | C | I | C | I |

---

## 4. Features & Requirements

### 4.1 Feature Priority (MoSCoW)

| Priority | Label | Arti |
|----------|-------|------|
| P0 | **Must Have** | Wajib ada — tanpa ini MVP tidak bisa dirilis |
| P1 | **Should Have** | Penting, tapi bisa dirilis tanpa ini di fase pertama |
| P2 | **Could Have** | Nice-to-have, masuk backlog setelah MVP |
| P3 | **Won't Have** | Di-skip untuk saat ini |

### 4.2 Feature List

| ID | Feature | Priority | Tier | Status | PIC | Notes |
|----|---------|----------|------|--------|-----|-------|
| F-01 | Authentication / Login | P0 | Free | Todo | [Nama] | Email + Google OAuth |
| F-02 | Dashboard / Home | P0 | Free | Todo | [Nama] | [...] |
| F-03 | [Core Feature 1] | P0 | Free | Todo | [Nama] | [...] |
| F-04 | [Core Feature 2] | P0 | Starter | Todo | [Nama] | `[PAID]` — hanya tier berbayar |
| F-05 | Push Notification | P1 | Free | Backlog | [Nama] | [...] |
| F-06 | Profile & Settings | P1 | Free | Backlog | [Nama] | [...] |
| F-07 | Laporan / Export | P2 | Pro | Backlog | - | `[PAID]` |
| F-08 | Upgrade / Paywall UI | P0 | - | Todo | [Nama] | Wajib kalau SaaS |

### 4.3 Functional Requirements

#### F-01: Authentication
**Deskripsi:** User bisa register, login, dan logout dari aplikasi.

**Requirements:**
- [ ] User bisa register dengan email dan password
- [ ] User bisa login dengan Google OAuth
- [ ] Session tersimpan (auto-login) selama 7 hari via refresh token
- [ ] Forgot password via email reset link
- [ ] Logout menghapus local session dan revoke refresh token di server
- [ ] Password di-hash dengan bcrypt sebelum disimpan

**Acceptance Criteria:**
```gherkin
Scenario: Login berhasil
  GIVEN user sudah terdaftar dengan email valid
  WHEN user memasukkan email dan password yang benar
  THEN user diarahkan ke halaman dashboard
  AND access token dan refresh token disimpan secara aman

Scenario: Login gagal
  GIVEN user memasukkan password yang salah
  WHEN user tap tombol login
  THEN muncul error message "Email atau password tidak valid"
  AND user tetap di halaman login

Scenario: Lockout setelah percobaan berulang
  GIVEN user sudah gagal login 5 kali
  WHEN user mencoba login lagi
  THEN akun terkunci sementara selama 15 menit
  AND user mendapat notifikasi email

Scenario: Access token expired
  GIVEN access token user sudah expired (1 jam)
  WHEN user mencoba akses endpoint protected
  THEN sistem otomatis refresh menggunakan refresh token
  AND jika refresh token juga expired, user di-redirect ke login
```

---

#### F-0X: [Nama Feature]
**Deskripsi:** [Deskripsi singkat feature]

**Requirements:**
- [ ] [Requirement 1]
- [ ] [Requirement 2]

**Acceptance Criteria:**
```gherkin
Scenario: [Nama scenario]
  GIVEN [kondisi awal]
  WHEN [aksi user]
  THEN [hasil yang diharapkan]
  AND [kondisi tambahan jika ada]
```

---

### 4.4 Non-Functional Requirements

| Kategori | Requirement | Target | Priority |
|----------|-------------|--------|----------|
| **Performance** | API response time (p95) | < 500ms | P0 |
| **Performance** | App cold start time | < 3 detik | P0 |
| **Availability** | Backend uptime | > 99.5% | P0 |
| **Security** | Password hashing | bcrypt, cost factor 12 | P0 |
| **Security** | JWT access token expiry | 1 jam | P0 |
| **Security** | JWT refresh token expiry | 7 hari | P0 |
| **Security** | HTTPS only (production) | Wajib | P0 |
| **Security** | Rate limiting | 100 req/min per IP | P0 |
| **Scalability** | Concurrent users | [X] tanpa degradasi | P1 |
| **Compatibility** | Min Android version | Android 8.0 (API 26) | P0 |
| **Compatibility** | Min iOS version | iOS 13.0 | P0 |
| **Offline** | Offline capability | [Ya — fitur X / Tidak] | P1 |

---

## 5. User Stories

### Epic 1: [Nama Epic]

| ID | User Story | Priority | Story Points |
|----|-----------|----------|-------------|
| US-01 | As a **new user**, I want to **register with email** so that **I can create an account** | P0 | 3 |
| US-02 | As a **user**, I want to **login with Google** so that **I don't need another password** | P0 | 2 |
| US-03 | As a **user**, I want to **reset my password via email** so that **I can recover my account** | P0 | 2 |

### Epic 2: [Nama Epic]

| ID | User Story | Priority | Story Points |
|----|-----------|----------|-------------|
| US-04 | As a **user**, I want to **[action]** so that **[benefit]** | P0 | [X] |
| US-05 | As a **user**, I want to **[action]** so that **[benefit]** | P1 | [X] |

---

## 6. Technical Architecture

> **Note for AI:** Section ini adalah referensi utama untuk semua keputusan teknis.
> Selalu konsisten dengan tech stack, naming convention, pola arsitektur,
> struktur folder, dan format API response yang didefinisikan di sini.

### 6.1 Tech Stack

| Layer | Technology | Version | Keterangan |
|-------|-----------|---------|------------|
| **Mobile** | Flutter | 3.x | Android + iOS |
| **Web (jika ada)** | [Next.js / React] | [...] | Admin dashboard |
| **Backend** | FastAPI | 0.110+ | REST API, Python 3.11+ |
| **Database** | [PostgreSQL / SQLite] | [...] | Primary data store |
| **Cache** | Redis | [...] | Session, rate limiting |
| **Auth** | JWT (python-jose) | [...] | Access + refresh token |
| **Storage** | [Firebase Storage / S3] | [...] | File & media upload |
| **AI/ML** | [OpenAI API / Local LLM] | [...] | Model: [...] |
| **Push Notif** | Firebase Cloud Messaging | [...] | Android + iOS |
| **Monitoring** | Sentry | [...] | Error tracking |
| **Deployment** | [Railway / VPS / Vercel] | [...] | Env: staging, production |
| **State Mgmt** | [Riverpod / Provider / Bloc] | [...] | Flutter |
| **CI/CD** | GitHub Actions | [...] | Auto test + deploy |

### 6.2 System Architecture

```
+-------------------------------------------------------------+
|                        CLIENT LAYER                         |
|     Flutter App (Android/iOS)    |    Web Dashboard         |
+---------------------+-----------+-------------------------+--+
                      |  HTTPS / REST
+---------------------v-------------------------------------------+
|                     API GATEWAY                                 |
|          (Rate Limiting, Auth Middleware, CORS, Logging)        |
+---------------------+-------------------------------------------+
                      |
+---------------------v-------------------------------------------+
|                    APPLICATION LAYER                            |
|                    FastAPI Backend                              |
|   /auth  |  /users  |  /[domain]  |  /[domain]  |  /ai        |
+------+-------------------------------------------+-------------+
       |                                           |
  +----v----+   +----------+   +--------+   +-----v---------+
  |Postgres |   |  Redis   |   | File   |   | AI Service    |
  |   DB    |   |  Cache   |   |Storage |   |(OpenAI / LLM) |
  +---------+   +----------+   +--------+   +---------------+
```

### 6.3 Database Schema

#### Design Decisions:
- **Soft Delete:** Semua tabel menggunakan soft delete (`deleted_at`), bukan hard delete
- **Audit Fields:** Semua tabel wajib punya `created_at`, `updated_at`, `created_by`, `updated_by`
- **UUID:** Semua primary key menggunakan UUID v4
- **Naming:** snake_case untuk semua nama tabel dan kolom
- **Charset:** UTF-8 (utf8mb4 untuk MySQL, default untuk PostgreSQL)

#### DDL Schema:

```sql
-- ================================================================
-- TABLE: users
-- ================================================================
CREATE TABLE users (
    id              UUID            PRIMARY KEY DEFAULT gen_random_uuid(),
    name            VARCHAR(100)    NOT NULL,
    email           VARCHAR(255)    NOT NULL,
    password        VARCHAR(255)    NOT NULL,                   -- bcrypt hash
    role            VARCHAR(20)     NOT NULL DEFAULT 'user'
                    CHECK (role IN ('admin', 'user', 'moderator')),
    avatar_url      TEXT            NULL,
    is_active       BOOLEAN         NOT NULL DEFAULT true,
    last_login_at   TIMESTAMP       NULL,

    -- Soft delete
    deleted_at      TIMESTAMP       NULL,

    -- Audit fields
    created_at      TIMESTAMP       NOT NULL DEFAULT NOW(),
    updated_at      TIMESTAMP       NOT NULL DEFAULT NOW(),
    created_by      UUID            NULL,
    updated_by      UUID            NULL,

    CONSTRAINT uq_users_email UNIQUE (email)
);

CREATE INDEX idx_users_email       ON users(email);
CREATE INDEX idx_users_role        ON users(role);
CREATE INDEX idx_users_is_active   ON users(is_active);
CREATE INDEX idx_users_deleted_at  ON users(deleted_at) WHERE deleted_at IS NULL;


-- ================================================================
-- TABLE: refresh_tokens  (token rotation pattern)
-- ================================================================
CREATE TABLE refresh_tokens (
    id              UUID            PRIMARY KEY DEFAULT gen_random_uuid(),
    user_id         UUID            NOT NULL REFERENCES users(id) ON DELETE CASCADE,
    token_hash      VARCHAR(255)    NOT NULL,                   -- SHA-256 hash dari token
    expires_at      TIMESTAMP       NOT NULL,
    revoked_at      TIMESTAMP       NULL,                       -- NULL = masih valid
    created_at      TIMESTAMP       NOT NULL DEFAULT NOW(),

    CONSTRAINT uq_refresh_tokens_hash UNIQUE (token_hash)
);

CREATE INDEX idx_refresh_tokens_user_id    ON refresh_tokens(user_id);
CREATE INDEX idx_refresh_tokens_token_hash ON refresh_tokens(token_hash);


-- ================================================================
-- TABLE: [domain_entity]
-- ================================================================
CREATE TABLE [entity_name] (
    id              UUID            PRIMARY KEY DEFAULT gen_random_uuid(),
    user_id         UUID            NOT NULL REFERENCES users(id) ON DELETE RESTRICT,
    title           VARCHAR(255)    NOT NULL,
    description     TEXT            NULL,
    status          VARCHAR(30)     NOT NULL DEFAULT 'active'
                    CHECK (status IN ('active', 'inactive', 'draft')),
    amount          DECIMAL(15, 2)  NULL,
    metadata        JSONB           NULL,

    -- Soft delete
    deleted_at      TIMESTAMP       NULL,

    -- Audit fields
    created_at      TIMESTAMP       NOT NULL DEFAULT NOW(),
    updated_at      TIMESTAMP       NOT NULL DEFAULT NOW(),
    created_by      UUID            NULL REFERENCES users(id),
    updated_by      UUID            NULL REFERENCES users(id),

    CONSTRAINT uq_[entity]_[field] UNIQUE (user_id, title)
);

CREATE INDEX idx_[entity]_user_id    ON [entity_name](user_id);
CREATE INDEX idx_[entity]_status     ON [entity_name](status);
CREATE INDEX idx_[entity]_created_at ON [entity_name](created_at DESC);
CREATE INDEX idx_[entity]_deleted_at ON [entity_name](deleted_at) WHERE deleted_at IS NULL;
```

#### Table Relationships:

| Tabel | Relasi | Tabel | Tipe | On Delete |
|-------|--------|-------|------|-----------|
| `users` | has many | `[entity]` | 1:N | RESTRICT |
| `users` | has many | `refresh_tokens` | 1:N | CASCADE |
| `[entity]` | belongs to | `users` | N:1 | RESTRICT |

#### ERD (Mermaid):

```mermaid
erDiagram
    users {
        UUID id PK
        VARCHAR name
        VARCHAR email UK "NOT NULL"
        VARCHAR password "NOT NULL, bcrypt"
        VARCHAR role "DEFAULT user"
        BOOLEAN is_active "DEFAULT true"
        TIMESTAMP last_login_at
        TIMESTAMP deleted_at "soft delete"
        TIMESTAMP created_at
        TIMESTAMP updated_at
        UUID created_by
        UUID updated_by
    }

    refresh_tokens {
        UUID id PK
        UUID user_id FK
        VARCHAR token_hash UK "SHA-256"
        TIMESTAMP expires_at "NOT NULL"
        TIMESTAMP revoked_at "NULL = valid"
        TIMESTAMP created_at
    }

    entity_name {
        UUID id PK
        UUID user_id FK
        VARCHAR title "NOT NULL"
        TEXT description
        VARCHAR status "DEFAULT active"
        DECIMAL amount
        JSONB metadata
        TIMESTAMP deleted_at "soft delete"
        TIMESTAMP created_at
        TIMESTAMP updated_at
        UUID created_by FK
        UUID updated_by FK
    }

    users ||--o{ refresh_tokens : "has"
    users ||--o{ entity_name : "has"
```

#### Migration Management (Alembic):

```bash
# Apply migration
alembic upgrade head          # apply semua pending
alembic upgrade +1            # apply satu migration berikutnya
alembic current               # lihat posisi saat ini
alembic history               # lihat riwayat

# Rollback
alembic downgrade -1          # rollback satu migration
alembic downgrade [revision]  # rollback ke revision tertentu
```

**Aturan wajib migration:**
1. Jangan edit migration file yang sudah pernah di-run di production
2. Satu migration per PR — mudah di-review dan di-rollback
3. Selalu test fungsi `downgrade()` sebelum merge ke `main`
4. Kolom baru di tabel yang sudah ada data: tambah sebagai `NULL` dulu, isi data, baru set `NOT NULL` (3 langkah terpisah)
5. Jangan `DROP` kolom atau tabel langsung — soft-deprecate minimal 1 release dulu

**Rollback Procedure (Production Emergency):**
```
1. Alert tim via Slack/WA bahwa ada rollback
2. alembic downgrade -1
3. Deploy image backend versi sebelumnya
4. Verifikasi health check endpoint kembali 200
5. Baru cari root cause sebelum re-deploy
```

---

### 6.4 API Contract

#### Standard Response Format

```json
// Success — Single Resource
{
  "status": "success",
  "message": "Human-readable success message",
  "data": {}
}

// Success — Paginated List
{
  "status": "success",
  "message": "Data retrieved successfully",
  "data": [],
  "meta": {
    "page": 1,
    "limit": 20,
    "total": 100,
    "total_pages": 5,
    "has_next": true,
    "has_prev": false
  }
}

// Error
{
  "status": "error",
  "message": "Human-readable error message",
  "error_code": "SNAKE_CASE_ERROR_CODE",
  "errors": {
    "field_name": ["Pesan error untuk field ini"]
  }
}
```

#### Rate Limit Response Headers

Setiap response wajib menyertakan header berikut agar client bisa handle throttling dengan benar:

```
X-RateLimit-Limit: 100          // maksimum request per window
X-RateLimit-Remaining: 87       // sisa request yang boleh dibuat
X-RateLimit-Reset: 1706097600   // Unix timestamp kapan window reset
```

Saat limit tercapai (429 Too Many Requests):
```json
HTTP/1.1 429 Too Many Requests
Retry-After: 45

{
  "status": "error",
  "message": "Too many requests. Please try again in 45 seconds.",
  "error_code": "RATE_LIMIT_EXCEEDED"
}
```

**Mobile client wajib handle ini:** Baca header `Retry-After` dan tunda request, jangan langsung retry.

#### HTTP Status Code Reference

| Status | Digunakan untuk |
|--------|----------------|
| `200 OK` | GET, PUT, PATCH, DELETE berhasil |
| `201 Created` | POST berhasil membuat resource baru |
| `204 No Content` | DELETE tanpa response body |
| `400 Bad Request` | Validation error, request tidak valid |
| `401 Unauthorized` | Token tidak ada, invalid, atau expired |
| `403 Forbidden` | Token valid tapi role tidak punya akses ke resource ini |
| `404 Not Found` | Resource tidak ditemukan |
| `409 Conflict` | Duplikat data |
| `422 Unprocessable` | Business logic error (stok habis, saldo tidak cukup) |
| `429 Too Many Requests` | Rate limit tercapai |
| `500 Internal Server Error` | Unhandled server error |

#### API Versioning Strategy

- Semua endpoint menggunakan prefix `/api/v1/`
- **Breaking change** (ubah response field, hapus endpoint, ubah behavior) → naik ke `/api/v2/`
- **Non-breaking change** (tambah field baru, tambah endpoint) → tetap di `/api/v1/`
- `/v1` tidak langsung di-deprecated saat `/v2` rilis — minimal jalan paralel selama **3 bulan**
- Tambahkan header `Deprecation: true` dan `Sunset: [tanggal]` di endpoint yang akan dihapus
- Mobile app harus bisa hit `/api/v1/meta/version` untuk tahu minimum app version yang masih disupport

```
BASE URL: https://api.[project].com/api/v1
```

---

#### Endpoint: POST /api/v1/auth/register

**Description:** Register user baru
**Auth Required:** No (Public)
**Role Access:** -

**Headers:**
| Header | Value | Required |
|--------|-------|----------|
| Content-Type | application/json | Yes |

**Request Body:**
```json
{
  "name": "string",
  "email": "string",
  "password": "string",
  "password_confirm": "string"
}
```

**Validation Rules:**
| Field | Type | Required | Rules |
|-------|------|----------|-------|
| name | string | Yes | min:2, max:100 |
| email | string | Yes | email format, max:255, unique:users |
| password | string | Yes | min:8, harus ada 1 uppercase + 1 angka |
| password_confirm | string | Yes | harus sama dengan password |

**Response 201:**
```json
{
  "status": "success",
  "message": "Registration successful",
  "data": {
    "user": {
      "id": "550e8400-e29b-41d4-a716-446655440000",
      "name": "John Doe",
      "email": "john@example.com",
      "role": "user",
      "created_at": "2024-01-15T10:00:00Z"
    },
    "access_token": "eyJhbGci...",
    "refresh_token": "eyJhbGci...",
    "token_type": "bearer",
    "expires_in": 3600
  }
}
```

**Error Responses:**
| Status | Error Code | Kondisi |
|--------|-----------|---------|
| 400 | `VALIDATION_ERROR` | Field tidak valid |
| 409 | `EMAIL_EXISTS` | Email sudah terdaftar |
| 500 | `INTERNAL_ERROR` | Server error |

---

#### Endpoint: POST /api/v1/auth/login

**Description:** Login, dapatkan access + refresh token
**Auth Required:** No (Public)

**Request Body:**
```json
{
  "email": "string",
  "password": "string"
}
```

**Validation Rules:**
| Field | Type | Required | Rules |
|-------|------|----------|-------|
| email | string | Yes | email format |
| password | string | Yes | min:1 |

**Response 200:**
```json
{
  "status": "success",
  "message": "Login successful",
  "data": {
    "user": { "id": "...", "name": "...", "email": "...", "role": "..." },
    "access_token": "eyJhbGci...",
    "refresh_token": "eyJhbGci...",
    "token_type": "bearer",
    "expires_in": 3600
  }
}
```

**Error Responses:**
| Status | Error Code | Kondisi |
|--------|-----------|---------|
| 400 | `VALIDATION_ERROR` | Field kosong / format salah |
| 401 | `INVALID_CREDENTIALS` | Email atau password salah |
| 423 | `ACCOUNT_LOCKED` | Terkunci setelah 5x percobaan gagal |
| 403 | `ACCOUNT_INACTIVE` | Akun dinonaktifkan admin |

---

#### Endpoint: POST /api/v1/auth/refresh

**Description:** Tukar refresh token dengan access token baru (token rotation)
**Auth Required:** No — gunakan refresh token, bukan access token
**Role Access:** -

**Request Body:**
```json
{
  "refresh_token": "string"
}
```

**Validation Rules:**
| Field | Type | Required | Rules |
|-------|------|----------|-------|
| refresh_token | string | Yes | Non-empty JWT string |

**Response 200:**
```json
{
  "status": "success",
  "message": "Token refreshed successfully",
  "data": {
    "access_token": "eyJhbGci... (baru)",
    "refresh_token": "eyJhbGci... (baru — token lama langsung invalid)",
    "token_type": "bearer",
    "expires_in": 3600
  }
}
```

> **Token Rotation:** Setiap kali `/auth/refresh` dipanggil, refresh token lama langsung di-revoke
> dan refresh token baru diterbitkan. Mobile app wajib simpan refresh token baru dari response ini.

**Error Responses:**
| Status | Error Code | Kondisi |
|--------|-----------|---------|
| 401 | `REFRESH_TOKEN_INVALID` | Token tidak valid / tidak ditemukan di DB |
| 401 | `REFRESH_TOKEN_EXPIRED` | Token sudah melewati masa berlaku — user harus login ulang |
| 401 | `REFRESH_TOKEN_REVOKED` | Token sudah di-revoke (logout device lain / security breach) |

---

#### Endpoint: GET /api/v1/[resource]

**Description:** List resource dengan pagination
**Auth Required:** Yes (Bearer Token)
**Role Access:** `admin`, `user`

**Headers:**
| Header | Value | Required |
|--------|-------|----------|
| Authorization | Bearer {access_token} | Yes |

**Query Parameters:**
| Param | Type | Default | Description |
|-------|------|---------|-------------|
| page | integer | 1 | Halaman ke- |
| limit | integer | 20 | Item per halaman (max: 100) |
| search | string | - | Search by nama/title |
| status | string | - | Filter: `active`, `inactive`, `draft` |
| sort_by | string | `created_at` | Field untuk sorting |
| sort_order | string | `desc` | `asc` atau `desc` |

**Response 200:** (paginated format — lihat Standard Response Format)

**Error Responses:**
| Status | Error Code | Kondisi |
|--------|-----------|---------|
| 401 | `UNAUTHORIZED` | Token tidak ada / expired |
| 403 | `FORBIDDEN` | Role tidak punya akses |

---

#### Endpoint: POST /api/v1/[resource]

**Description:** Buat resource baru
**Auth Required:** Yes
**Role Access:** `admin`, `user`

**Request Body:**
```json
{
  "title": "string",
  "description": "string",
  "status": "string"
}
```

**Validation Rules:**
| Field | Type | Required | Rules |
|-------|------|----------|-------|
| title | string | Yes | min:1, max:255 |
| description | string | No | max:5000 |
| status | string | No | enum: active, inactive, draft; default: active |

**Response 201:** (single resource format)

---

#### Endpoint: GET /api/v1/[resource]/:id

**Description:** Detail satu resource
**Auth Required:** Yes
**Role Access:** `admin` (semua), `user` (hanya milik sendiri)

**Path Parameters:**
| Param | Type | Required |
|-------|------|----------|
| id | UUID | Yes |

**Response 200:** (single resource format)

**Error Responses:**
| Status | Error Code | Kondisi |
|--------|-----------|---------|
| 403 | `FORBIDDEN` | User akses resource milik orang lain |
| 404 | `NOT_FOUND` | Resource tidak ditemukan |

---

#### Endpoint: PUT /api/v1/[resource]/:id

**Description:** Full update — **semua field wajib dikirim**
**Auth Required:** Yes
**Role Access:** `admin`, `user` (hanya milik sendiri)

> **Kapan pakai PUT vs PATCH:**
> Pakai `PUT` kalau ingin replace semua field sekaligus (seperti form edit lengkap).
> Pakai `PATCH` kalau ingin update satu atau beberapa field saja.

**Request Body:** Sama seperti POST — semua field required

**Response 200:** (single resource format — resource setelah di-update)

---

#### Endpoint: PATCH /api/v1/[resource]/:id

**Description:** Partial update — **hanya kirim field yang ingin diubah**
**Auth Required:** Yes
**Role Access:** `admin`, `user` (hanya milik sendiri)

**Request Body:** (semua field optional, kirim minimal satu)
```json
{
  "title": "string",
  "description": "string",
  "status": "string"
}
```

**Validation Rules:**
| Field | Type | Required | Rules |
|-------|------|----------|-------|
| title | string | No | min:1, max:255 (jika dikirim) |
| description | string | No | max:5000 (jika dikirim) |
| status | string | No | enum: active, inactive, draft (jika dikirim) |

> **Catatan:** Request body tanpa field sama sekali (atau `{}`) dianggap no-op dan
> mengembalikan 400 dengan error `NO_FIELDS_PROVIDED`.

**Response 200:**
```json
{
  "status": "success",
  "message": "Resource updated successfully",
  "data": { ...resource_setelah_update }
}
```

**Error Responses:**
| Status | Error Code | Kondisi |
|--------|-----------|---------|
| 400 | `NO_FIELDS_PROVIDED` | Request body kosong atau tidak ada field valid |
| 400 | `VALIDATION_ERROR` | Field yang dikirim tidak valid |
| 403 | `FORBIDDEN` | User akses resource milik orang lain |
| 404 | `NOT_FOUND` | Resource tidak ditemukan |

---

#### Endpoint: DELETE /api/v1/[resource]/:id

**Description:** Hapus resource (soft delete — set `deleted_at = NOW()`)
**Auth Required:** Yes
**Role Access:** `admin`

**Response 200:**
```json
{
  "status": "success",
  "message": "Resource deleted successfully",
  "data": null
}
```

---

### 6.5 Project Structure

```
[project-name]/
├── frontend/                        # Flutter App
│   ├── lib/
│   │   ├── core/
│   │   │   ├── constants/           # AppColors, AppStrings, AppRoutes
│   │   │   ├── errors/              # Failure classes
│   │   │   ├── network/             # Dio client, interceptors, token refresh
│   │   │   ├── theme/               # AppTheme, TextStyles
│   │   │   └── utils/               # Helpers, extensions
│   │   ├── data/
│   │   │   ├── datasources/         # Remote (API) & Local (SQLite/SharedPrefs)
│   │   │   ├── models/              # Data models + JSON serialization
│   │   │   └── repositories/        # Implementasi repository
│   │   ├── domain/
│   │   │   ├── entities/            # Pure business objects
│   │   │   ├── repositories/        # Abstract repository interfaces
│   │   │   └── usecases/            # Business logic per use case
│   │   └── presentation/
│   │       ├── pages/               # Screen widgets (satu folder per feature)
│   │       ├── widgets/             # Reusable widgets
│   │       └── providers/           # State management (Riverpod/Bloc)
│   ├── test/                        # Mirror struktur lib/
│   └── pubspec.yaml
│
├── backend/                         # FastAPI
│   ├── app/
│   │   ├── api/
│   │   │   ├── v1/
│   │   │   │   ├── auth.py
│   │   │   │   ├── users.py
│   │   │   │   └── [domain].py
│   │   │   └── deps.py              # get_db, get_current_user, require_role
│   │   ├── core/
│   │   │   ├── config.py            # Settings dari .env (pydantic BaseSettings)
│   │   │   ├── security.py          # JWT, password hashing, token rotation
│   │   │   └── logging.py           # Structured JSON logger setup
│   │   ├── db/
│   │   │   ├── base.py              # Base model dengan audit fields
│   │   │   ├── session.py           # DB connection pool
│   │   │   └── migrations/          # Alembic migration files
│   │   ├── models/                  # SQLAlchemy ORM models
│   │   ├── schemas/                 # Pydantic request/response schemas
│   │   ├── services/                # Business logic
│   │   └── utils/                   # Helpers
│   ├── tests/                       # pytest
│   │   ├── unit/
│   │   ├── integration/
│   │   └── load/                    # locust/k6 scripts
│   ├── main.py
│   ├── requirements.txt
│   └── .env.example                 # Template env vars (JANGAN taruh .env di repo)
│
├── docs/
│   ├── PRD.md
│   ├── API.md
│   └── ARCHITECTURE.md
│
├── .github/
│   └── workflows/
│       ├── test.yml
│       └── deploy.yml
│
└── README.md
```

#### Environment Variables (.env.example)

```bash
# ================================================================
# APPLICATION
# ================================================================
APP_NAME=[project-name]
APP_ENV=development                    # development | staging | production
APP_DEBUG=true                         # false di production
APP_SECRET_KEY=your-secret-key-here    # min 32 char, random, JANGAN share

# ================================================================
# DATABASE
# ================================================================
DATABASE_URL=postgresql://user:password@localhost:5432/[db_name]
# DATABASE_URL=sqlite:///./dev.db      # alternatif untuk development lokal

# ================================================================
# REDIS
# ================================================================
REDIS_URL=redis://localhost:6379/0

# ================================================================
# JWT / AUTH
# ================================================================
JWT_SECRET_KEY=your-jwt-secret-here    # BERBEDA dari APP_SECRET_KEY
JWT_ALGORITHM=HS256
JWT_ACCESS_TOKEN_EXPIRE_MINUTES=60     # 1 jam
JWT_REFRESH_TOKEN_EXPIRE_DAYS=7        # 7 hari

# ================================================================
# THIRD-PARTY SERVICES
# ================================================================
# Firebase
FIREBASE_PROJECT_ID=
FIREBASE_PRIVATE_KEY=
FIREBASE_CLIENT_EMAIL=

# OpenAI / AI Service
OPENAI_API_KEY=
OPENAI_MODEL=gpt-4o-mini

# Payment Gateway
MIDTRANS_SERVER_KEY=
MIDTRANS_CLIENT_KEY=
MIDTRANS_IS_PRODUCTION=false

# WhatsApp Business
WA_API_URL=
WA_API_TOKEN=
WA_PHONE_NUMBER_ID=

# ================================================================
# MONITORING
# ================================================================
SENTRY_DSN=
```

---

### 6.6 Third-Party Integrations

| Service | Tujuan | SDK / Library | Env | Notes |
|---------|--------|---------------|-----|-------|
| Firebase Auth | Auth + Google OAuth | firebase_auth | All | [...] |
| Firebase FCM | Push notification | firebase_messaging | All | [...] |
| Firebase Crashlytics | Crash reporting | firebase_crashlytics | All | [...] |
| OpenAI / Groq | AI features | openai SDK | All | Model: [...] |
| Midtrans / QRIS | Payment | midtranspy | Staging + Prod | Sandbox dulu |
| WhatsApp Business | Notifikasi WA | REST API | Prod | [...] |
| Sentry | Error monitoring | sentry-sdk[fastapi] | All | DSN di .env |

---

## 7. Coding Standards

> **Note for AI:** Semua kode yang digenerate WAJIB mengikuti aturan di section ini.

### 7.1 General Principles

- **Clean Architecture** — Pisahkan concerns: presentation, domain, data. Jangan bypass layer.
- **Single Responsibility** — Satu class/function, satu tanggung jawab.
- **DRY** — Extract fungsi yang dipakai lebih dari 2 kali.
- **KISS** — Jangan over-engineer sebelum ada kebutuhan nyata.
- **Fail Fast** — Validasi input di awal, jangan biarkan data invalid masuk ke business logic.
- **No Magic Numbers** — Semua konstanta harus diberi nama.
- **Priority Rule** — Jangan implement fitur P1 sebelum semua P0 selesai dan di-test.
- **File Structure Rule** — Jangan membuat file di luar struktur yang sudah ditentukan di Section 6.5.

### 7.2 Backend Standards (Python / FastAPI)

```python
# Naming Conventions
snake_case        # variabel, fungsi, nama file, folder, kolom DB
PascalCase        # class, Pydantic schema, SQLAlchemy model
SCREAMING_SNAKE   # konstanta
kebab-case        # URL endpoint (/user-profile bukan /userProfile)

# Rules
# - Semua fungsi harus punya type annotation (parameter + return type)
# - Semua public function harus punya docstring minimal satu baris
# - Jangan return raw dict — selalu pakai Pydantic response schema
# - Jangan query DB langsung di router — selalu lewat service/repository
# - Soft delete: update deleted_at = NOW(), jangan DELETE FROM
# - Semua config dari .env via pydantic BaseSettings, jangan hardcode
# - Custom exception via AppException, bukan raise generic Exception
```

### 7.3 Frontend/Mobile Standards (Flutter / Dart)

```dart
// Naming Conventions
camelCase         // variabel, parameter, method
PascalCase        // class, Widget, enum
snake_case        // nama file, nama folder, asset name
SCREAMING_SNAKE   // konstanta

// Rules
// - Extract widget kalau ada lebih dari 3 level nesting
// - Gunakan const constructor di mana memungkinkan (performance)
// - Jangan taruh business logic di dalam Widget build()
// - Semua API call melalui repository, jangan langsung di widget
// - Handle 3 state: loading, success, error — jangan biarkan state limbo
// - Semua string yang tampil ke user harus bisa di-localize (siapkan dari awal)
```

### 7.4 API Response Format Standard

```python
# Gunakan response helper ini di semua endpoint — jangan return dict manual

from app.schemas.response import success_response, error_response, paginated_response

# Single resource
return success_response(data=user_schema, message="User retrieved")

# Paginated list
return paginated_response(data=users, total=100, page=1, limit=20)

# Error — biasanya di-raise via AppException, ditangkap global handler
raise AppException(status_code=404, error_code="NOT_FOUND", message="User not found")
```

### 7.5 Git Workflow

```
Branch Naming:
  main                     # production — protected, merge via PR only
  develop                  # staging — integration branch
  feature/[F-ID]-[desc]    # feature/F03-user-profile
  fix/[desc]               # fix/login-token-null
  hotfix/[desc]            # urgent fix ke production

Commit Message (Conventional Commits):
  feat(auth): add Google OAuth login
  fix(api): handle null response from payment gateway
  chore(deps): update flutter to 3.19.0
  refactor(user): extract validation to service layer
  test(auth): add unit tests for login use case
  docs(api): update endpoint documentation

Pull Request:
  - Wajib ada deskripsi singkat apa yang berubah dan kenapa
  - Link ke task / issue (GitHub Issues, Linear, Notion)
  - Minimal 1 approval sebelum merge
  - Semua CI checks harus hijau
  - Squash merge ke develop, regular merge ke main
```

### 7.6 Linting & Formatting Tools

**Backend (Python):**

| Tool | Tujuan | Config |
|------|--------|--------|
| `black` | Auto code formatter — standarisasi whitespace dan style | `pyproject.toml` |
| `isort` | Auto sort import secara konsisten | `pyproject.toml` |
| `ruff` | Linter cepat (gantikan flake8 + pylint) | `pyproject.toml` |
| `mypy` | Static type checker | `pyproject.toml` |

```toml
# pyproject.toml
[tool.black]
line-length = 88
target-version = ["py311"]

[tool.isort]
profile = "black"
line_length = 88

[tool.ruff]
line-length = 88
select = ["E", "F", "W", "I"]
ignore = ["E501"]

[tool.mypy]
python_version = "3.11"
strict = true
```

Wajib dijalankan sebelum commit:
```bash
black app/ tests/
isort app/ tests/
ruff check app/ tests/
mypy app/
```

**Mobile (Flutter/Dart):**

```bash
dart format lib/ test/
dart analyze lib/ test/
```

```yaml
# analysis_options.yaml
analyzer:
  strong-mode:
    implicit-casts: false
    implicit-dynamic: false
  errors:
    missing_required_param: error
    missing_return: error
    dead_code: warning
linter:
  rules:
    - prefer_const_constructors
    - prefer_final_fields
    - avoid_print
    - always_declare_return_types
```

**Pre-commit hook (sangat direkomendasikan):**
```yaml
# .pre-commit-config.yaml
repos:
  - repo: https://github.com/psf/black
    rev: 23.12.0
    hooks:
      - id: black
  - repo: https://github.com/pycqa/isort
    rev: 5.13.0
    hooks:
      - id: isort
  - repo: https://github.com/astral-sh/ruff-pre-commit
    rev: v0.3.0
    hooks:
      - id: ruff
```

---

## 8. Testing Strategy

### 8.1 Testing Pyramid

```
         /\
        /E2E\          <- Sedikit, lambat — hanya critical happy path
       /------\
      /  Integ  \      <- Medium — API endpoint + DB interaction
     /------------\
    /  Unit Tests  \   <- Banyak, cepat — logic, functions, use cases
   /----------------\
```

### 8.2 Unit Testing

**Yang di-test:** Business logic, service layer, use cases, utility functions, validasi

```python
# tests/unit/test_user_service.py
def test_register_success(mock_repo, valid_user_data):
    result = user_service.register(valid_user_data)
    assert result.email == valid_user_data["email"]
    mock_repo.create.assert_called_once()

def test_register_duplicate_email_raises(mock_repo, existing_user):
    mock_repo.get_by_email.return_value = existing_user
    with pytest.raises(EmailAlreadyExistsError):
        user_service.register({"email": existing_user.email, ...})
```

```dart
// test/domain/usecases/login_usecase_test.dart
void main() {
  group('LoginUseCase', () {
    test('returns User on success', () async {
      when(mockRepo.login(any)).thenAnswer((_) async => Right(tUser));
      final result = await loginUseCase(LoginParams(email: '...', password: '...'));
      expect(result, Right(tUser));
    });
  });
}
```

### 8.3 Integration Testing

**Yang di-test:** API endpoints end-to-end, termasuk DB interaction

```python
# tests/integration/test_auth_api.py
def test_register_success(client, db_session):
    response = client.post("/api/v1/auth/register", json={
        "name": "Test User",
        "email": "test@example.com",
        "password": "Test1234!",
        "password_confirm": "Test1234!"
    })
    assert response.status_code == 201
    assert response.json()["status"] == "success"
    assert "access_token" in response.json()["data"]
    assert "refresh_token" in response.json()["data"]

def test_refresh_token_rotation(client, authenticated_user):
    old_refresh = authenticated_user["refresh_token"]
    response = client.post("/api/v1/auth/refresh", json={"refresh_token": old_refresh})
    assert response.status_code == 200
    new_refresh = response.json()["data"]["refresh_token"]
    assert new_refresh != old_refresh  # token baru harus berbeda

    # token lama harus sudah tidak bisa dipakai
    retry = client.post("/api/v1/auth/refresh", json={"refresh_token": old_refresh})
    assert retry.status_code == 401
    assert retry.json()["error_code"] == "REFRESH_TOKEN_REVOKED"
```

### 8.4 UI / Widget Testing (Flutter)

```dart
testWidgets('shows error when login fails', (tester) async {
  await tester.pumpWidget(const LoginPage());
  await tester.enterText(find.byKey(const Key('email_field')), 'wrong@email.com');
  await tester.tap(find.byKey(const Key('login_button')));
  await tester.pumpAndSettle();
  expect(find.text('Email atau password tidak valid'), findsOneWidget);
});
```

### 8.5 Coverage Targets

| Layer | Minimum Coverage | Tool |
|-------|-----------------|------|
| Backend Unit | 70% | pytest-cov |
| Backend Integration | Semua P0 endpoint | pytest |
| Flutter Unit | 60% | flutter test --coverage |
| Flutter Widget | Screen P0 | flutter test |

### 8.6 Testing Tools

| Tool | Platform | Tujuan |
|------|----------|--------|
| pytest | Python | Unit + integration |
| pytest-cov | Python | Coverage report |
| factory-boy | Python | Test data factory |
| respx / responses | Python | Mock HTTP requests |
| flutter_test | Flutter | Unit + widget |
| mocktail | Flutter | Mocking dependencies |

### 8.7 Load & Performance Testing

**Tujuan:** Verifikasi bahwa API memenuhi target di Section 2.5 sebelum naik ke production.

**Tools:**

| Tool | Tujuan | Install |
|------|--------|---------|
| `locust` | Load testing berbasis Python — skenario realistis | `pip install locust` |
| `k6` | Modern load testing, scripting JS, CI-friendly | `brew install k6` |
| Flutter DevTools | App performance profiling, widget rebuild tracking | built-in |

**Skenario Wajib (jalankan di staging, bukan production):**

| Skenario | Concurrent Users | Duration | Expected |
|----------|-----------------|----------|---------|
| Baseline Load | [X] users normal | 10 menit | p95 < 500ms, error < 0.5% |
| Spike Test | 3x normal, naik tiba-tiba | 5 menit | Sistem recover dalam 60 detik |
| Endurance | [X] users normal | 30 menit | Tidak ada memory leak, latency stabil |
| AI Endpoint | [X] concurrent AI calls | 5 menit | Timeout < 30s, ada fallback response |

**Cara Jalankan (locust):**
```bash
locust -f tests/load/locustfile.py \
  --host=https://staging-api.[domain].com \
  --users=100 \
  --spawn-rate=10 \
  --run-time=10m
```

**Kapan Dijalankan:**
- Wajib sebelum setiap release ke production
- Setelah ada perubahan signifikan di query DB atau modul AI
- Saat DB index baru ditambahkan (verifikasi improvement)

---

## 9. Logging, Monitoring & Error Handling

### 9.1 Log Levels

| Level | Kapan | Contoh |
|-------|-------|--------|
| `DEBUG` | Detail teknis, development only — jangan di production | Raw query, payload |
| `INFO` | Event normal penting | User login, order created |
| `WARNING` | Tidak ideal tapi tidak error | Retry ke-2, deprecated endpoint |
| `ERROR` | Error tertangani — app masih jalan | Payment failed, email tidak terkirim |
| `CRITICAL` | Error fatal | DB connection lost, disk full |

### 9.2 Log Format (Structured JSON)

```json
{
  "timestamp": "2024-01-15T10:30:00.000Z",
  "level": "INFO",
  "service": "api",
  "request_id": "req_550e8400",
  "user_id": "uuid-or-null",
  "method": "POST",
  "path": "/api/v1/auth/login",
  "status_code": 200,
  "duration_ms": 145,
  "message": "User login successful",
  "extra": {}
}
```

### 9.3 Yang Wajib Di-log

**Log ini:**
- Setiap incoming HTTP request (method, path, status, duration)
- Setiap error dengan full stack trace
- Aksi kritis: register, login, logout, perubahan data penting, payment
- External service calls + response time (OpenAI, payment, WA)

**Jangan log ini (sensitive data):**
- Password dalam bentuk apapun
- Access token dan refresh token (log hanya `user_id`)
- Data pribadi sensitif (nomor KTP, data medis)
- Full request body kalau ada field password/token — mask dulu

### 9.4 Error Handling Pattern

```python
# app/core/exceptions.py
class AppException(Exception):
    def __init__(self, status_code: int, error_code: str, message: str, errors: dict = None):
        self.status_code = status_code
        self.error_code = error_code
        self.message = message
        self.errors = errors or {}

# main.py — global exception handler
@app.exception_handler(AppException)
async def app_exception_handler(request, exc: AppException):
    logger.error(f"{exc.error_code}: {exc.message}", extra={"errors": exc.errors})
    return JSONResponse(status_code=exc.status_code, content={
        "status": "error",
        "message": exc.message,
        "error_code": exc.error_code,
        "errors": exc.errors
    })

@app.exception_handler(Exception)
async def unhandled_exception_handler(request, exc: Exception):
    logger.critical(f"Unhandled exception: {exc}", exc_info=True)
    return JSONResponse(status_code=500, content={
        "status": "error",
        "message": "Internal server error",
        "error_code": "INTERNAL_ERROR"
    })
```

### 9.5 Monitoring & Alerting

| Tool | Tujuan | Alert Trigger |
|------|--------|---------------|
| Sentry | Error tracking backend + mobile | New error type, error rate > 1% |
| Firebase Crashlytics | Mobile crash reporting | Crash rate > 0.5% |
| [Uptime Robot] | Uptime monitoring | Downtime > 1 menit |
| [Grafana / Datadog] | Metrics dashboard (advanced) | p95 latency > 1s, 5xx rate > 0.5% |

**Health Check Endpoint (wajib ada):**
```
GET /health
```
```json
{
  "status": "healthy",
  "version": "1.0.0",
  "timestamp": "2024-01-15T10:00:00Z",
  "services": {
    "database": "healthy",
    "redis": "healthy",
    "storage": "healthy"
  }
}
```

---

## 10. Data Privacy & Compliance

<!--
  Penting untuk semua app yang mengumpulkan data user di Indonesia.
  Relevan ke UU PDP (Undang-undang Perlindungan Data Pribadi No. 27 Tahun 2022)
  yang berlaku penuh sejak Oktober 2024.
  Kalau ini internal tool tanpa data user nyata, tandai section ini sebagai N/A.
-->

### 10.1 Data Inventory

| Data yang Dikumpulkan | Tujuan | Disimpan Di | Retention | Sensitif? |
|----------------------|--------|-------------|-----------|-----------|
| Nama, email | Identifikasi akun | PostgreSQL | Selama akun aktif + 1 tahun | No |
| Password (hashed) | Autentikasi | PostgreSQL | Selama akun aktif | Yes |
| Avatar URL | Profil | Cloud Storage | Selama akun aktif | No |
| Device token (FCM) | Push notification | PostgreSQL | Selama akun aktif | No |
| Log aktivitas | Audit trail, debugging | Logging service | 90 hari | No |
| [Data bisnis lainnya] | [...] | [...] | [...] | [...] |

### 10.2 User Rights (UU PDP)

User berhak mendapatkan:

| Hak | Implementasi di Produk |
|-----|----------------------|
| **Hak akses** (tahu data apa yang disimpan) | Endpoint `GET /api/v1/users/me/data` — return semua data user |
| **Hak koreksi** (perbaiki data yang salah) | Endpoint `PATCH /api/v1/users/me` |
| **Hak penghapusan** | Endpoint `DELETE /api/v1/users/me` — soft delete + anonymize PII |
| **Hak portabilitas** (export data) | Endpoint `GET /api/v1/users/me/export` — return JSON |
| **Hak keberatan** (opt-out processing) | Settings: opt-out analytics, marketing |

### 10.3 Data Security Checklist

- [ ] Password di-hash dengan bcrypt (cost factor >= 12)
- [ ] Semua komunikasi menggunakan HTTPS
- [ ] Data di-encrypt at rest (jika cloud provider support, aktifkan)
- [ ] PII tidak pernah muncul di log
- [ ] Access ke data production dibatasi — hanya via role yang perlu
- [ ] Regular backup dengan encryption
- [ ] Breach response plan tersedia (siapa yang dihubungi kalau ada data leak)

### 10.4 Privacy Policy & Terms of Service

- [ ] Privacy Policy sudah ditulis dan bisa diakses dari app
- [ ] Terms of Service sudah tersedia
- [ ] User wajib setuju sebelum bisa register (checkbox, bukan pre-checked)
- [ ] Halaman Privacy Policy dan ToS punya URL permanen (tidak boleh berubah)

---

## 11. UI/UX Requirements

### 11.1 Screen List

| ID | Screen | Persona | Priority | Notes |
|----|--------|---------|----------|-------|
| S-01 | Splash Screen | Semua | P0 | Cek session, animasi logo singkat |
| S-02 | Onboarding | New User | P1 | Max 3 slide, bisa di-skip |
| S-03 | Login | Semua | P0 | Email + Google OAuth |
| S-04 | Register | Semua | P0 | [...] |
| S-05 | Forgot Password | Semua | P0 | Via email |
| S-06 | Dashboard / Home | User | P0 | [...] |
| S-07 | [Core Screen 1] | User | P0 | [...] |
| S-08 | [Core Screen 2] | User | P0 | [...] |
| S-09 | Profile & Settings | User | P1 | Termasuk: hapus akun, export data |
| S-10 | Notification Center | User | P1 | [...] |
| S-11 | Upgrade / Paywall | User | P0 | Kalau SaaS — wajib di MVP |

### 11.2 Design References

- **Design Tool:** [Figma / Canva]
- **Design Link:** [URL ke Figma file]
- **Design System:** [Material 3 / Custom]
- **Primary:** `#[HEXCODE]`
- **Secondary:** `#[HEXCODE]`
- **Background:** `#[HEXCODE]`
- **Error:** `#[HEXCODE]`

### 11.3 User Flow Utama

```
User buka app
  +-- [Belum login] -> Splash -> Login
  |                               +-- Berhasil -> Dashboard
  |                               +-- Belum daftar -> Register
  +-- [Sudah login] -> Splash -> Dashboard
                                   +-- Feature A -> ...
                                   +-- Feature B -> ...
```

---

## 12. Sprint Planning & Timeline

### 12.1 Communication Cadence

| Meeting | Frekuensi | Durasi | Peserta | Output |
|---------|-----------|--------|---------|--------|
| Daily Standup | Setiap hari kerja | 15 menit max | Semua developer + PM | Update progress, blocker |
| Sprint Planning | Setiap awal sprint | 1-2 jam | Semua tim | Sprint backlog, commitment |
| Sprint Review / Demo | Setiap akhir sprint | 1 jam | Semua tim + stakeholder | Demo fitur, feedback |
| Sprint Retrospective | Setiap akhir sprint | 45 menit | Semua developer + PM | Action items improvement |
| Weekly Sync | Setiap Jumat | 30 menit | PM + stakeholder | Progress update, blockers |

**Format Daily Standup (async via teks juga OK):**
```
1. Kemarin ngerjain apa?
2. Hari ini mau ngerjain apa?
3. Ada blocker?
```

**Reporting ke Stakeholder:**
- Weekly summary setiap Jumat via email/Notion
- Demo setiap akhir sprint (bukan hanya laporan teks)
- Kalau ada risiko atau perubahan timeline, langsung escalate — jangan tunggu meeting

### 12.2 Phases / Milestones

| Phase | Deliverable | Durasi | Target Date |
|-------|------------|--------|-------------|
| **Phase 0** | Setup: repo, CI/CD, boilerplate, DB, staging env | 1 minggu | [Tanggal] |
| **Phase 1** | MVP — semua P0 selesai, tested di staging | 3-4 minggu | [Tanggal] |
| **Phase 2** | Beta — P1 features + bug fix dari user testing | 2-3 minggu | [Tanggal] |
| **Phase 3** | Production launch + monitoring | 1 minggu | [Tanggal] |
| **Phase 4** | Post-launch iteration — P2 features | Ongoing | - |

### 12.3 Sprint Breakdown

#### Sprint 1 — [Tanggal]
**Goal:** Environment siap, semua developer bisa run project di local dan staging

| Task | PIC | Estimasi | Status |
|------|-----|----------|--------|
| Init repo + branch strategy | [Nama] | 0.5 hari | Todo |
| Setup Flutter project (clean arch structure) | [Nama] | 0.5 hari | Todo |
| Setup FastAPI boilerplate | [Nama] | 1 hari | Todo |
| Setup database + Alembic migration awal | [Nama] | 1 hari | Todo |
| Setup GitHub Actions CI | [Nama] | 0.5 hari | Todo |
| Deploy staging environment | [Nama] | 1 hari | Todo |
| Setup Sentry + health check endpoint | [Nama] | 0.5 hari | Todo |

#### Sprint 2 — [Tanggal]
**Goal:** Auth flow selesai end-to-end termasuk token rotation

| Task | PIC | Estimasi | Status |
|------|-----|----------|--------|
| Backend: register, login, logout endpoints | [Nama] | 2 hari | Todo |
| Backend: refresh token + token rotation | [Nama] | 1 hari | Todo |
| Backend: rate limiting middleware | [Nama] | 0.5 hari | Todo |
| Frontend: Login & Register screen | [Nama] | 2 hari | Todo |
| Frontend: Auto token refresh logic (Dio interceptor) | [Nama] | 1 hari | Todo |
| Test: Auth integration tests | [Nama] | 1 hari | Todo |

---

## 13. Dependencies

### 13.1 Internal Dependencies

| Task / Feature | Depends On | Notes |
|----------------|-----------|-------|
| Semua feature lain | F-01 Auth selesai | Gate utama |
| Frontend feature X | Backend endpoint X tersedia | Bisa paralel dengan mock data |
| Paywall / gating | Payment gateway terintegrasi | Blokir kalau payment belum siap |
| AI feature | AI API key tersedia + ditest | Jangan assume langsung jalan |
| Deploy production | Semua P0 done + load test passed | Urutan tidak bisa dibalik |

### 13.2 External Dependencies

| Dependency | Provider | Status | PIC | Deadline | Risk |
|-----------|---------|--------|-----|----------|------|
| Payment gateway API key | [Midtrans] | Pending | [Nama] | [Tanggal] | High |
| WhatsApp Business approval | Meta | Pending | [Nama] | [Tanggal] | Medium |
| Design final dari designer | Tim Internal | In Progress | [Nama] | [Tanggal] | Medium |
| Server / hosting provisioned | [Provider] | Todo | [Nama] | [Tanggal] | High |
| Firebase project setup | Google | Todo | [Nama] | [Tanggal] | Low |

### 13.3 Library Dependencies

**Backend (requirements.txt):**
```
fastapi>=0.110.0
uvicorn[standard]>=0.27.0
sqlalchemy>=2.0.0
alembic>=1.13.0
pydantic[email]>=2.6.0
pydantic-settings>=2.2.0
python-jose[cryptography]>=3.3.0
passlib[bcrypt]>=1.7.4
httpx>=0.27.0
redis>=5.0.0
sentry-sdk[fastapi]>=1.45.0
pytest>=8.0.0
pytest-asyncio>=0.23.0
pytest-cov>=4.1.0
locust>=2.24.0
black>=24.0.0
isort>=5.13.0
ruff>=0.3.0
```

**Flutter (pubspec.yaml):**
```yaml
dependencies:
  flutter_riverpod: ^2.5.1
  dio: ^5.4.3
  go_router: ^13.2.0
  flutter_secure_storage: ^9.0.0
  cached_network_image: ^3.3.1
  firebase_core: ^2.27.0
  firebase_auth: ^4.17.8
  firebase_messaging: ^14.7.15
  firebase_crashlytics: ^3.4.15

dev_dependencies:
  flutter_test:
    sdk: flutter
  mocktail: ^1.0.3
  build_runner: ^2.4.8
```

---

## 14. Risks & Mitigations

| ID | Risk | Likelihood | Impact | Mitigation | Owner |
|----|------|-----------|--------|------------|-------|
| R-01 | External API (payment/WA) tidak siap tepat waktu | High | High | Buat mock response, fitur bypass di staging | [PIC] |
| R-02 | Scope creep — request fitur baru saat dev | High | High | PRD freeze. Fitur baru otomatis backlog | PM |
| R-03 | Performance bottleneck di AI module | Medium | High | Test early, timeout + fallback response | Tech Lead |
| R-04 | Anggota tim tidak available mendadak | Medium | Medium | Dokumentasi baik, code review wajib, knowledge sharing | PM |
| R-05 | Security vulnerability | Low | Critical | Parameterized query, JWT best practice, security review | Tech Lead |
| R-06 | Budget habis sebelum MVP selesai | Low | High | Prioritas ketat, potong P1 kalau perlu | PM |
| R-07 | DB migration gagal di production | Low | Critical | Test downgrade() di staging, rollback procedure tersedia | Tech Lead |
| R-08 | Data breach / kebocoran data user | Low | Critical | Enkripsi, log tanpa PII, breach response plan | Tech Lead + PM |

---

## 15. Definition of Done (DoD)

### Feature Level

- [ ] Semua acceptance criteria (Section 4.3) terpenuhi
- [ ] Unit test ditulis dan passing
- [ ] Integration test untuk endpoint terkait passing
- [ ] Tidak ada breaking change di feature lain
- [ ] Dokumentasi API di-update jika ada perubahan endpoint
- [ ] Sudah di-test di staging dan device nyata
- [ ] Tidak ada unhandled error di log
- [ ] Code sudah di-review minimal 1 orang, semua comment resolved
- [ ] PR sudah di-merge ke `develop`

### Sprint Level

- [ ] Semua task sprint selesai (atau ada justifikasi yang jelas)
- [ ] Demo bisa dijalankan di staging tanpa error
- [ ] Sprint retrospective sudah dilakukan
- [ ] Backlog sprint berikutnya sudah di-groom

### Release Level (Production)

- [ ] Semua DoD feature level terpenuhi untuk P0 features
- [ ] Load test passed sesuai target di Section 2.5
- [ ] Security review selesai
- [ ] Rollback plan sudah disiapkan (termasuk DB rollback)
- [ ] Monitoring aktif (Sentry, uptime monitor)
- [ ] Privacy Policy dan ToS tersedia dari app
- [ ] README dan deployment guide sudah di-update

---

## 16. Open Questions

| ID | Pertanyaan | Owner | Deadline | Status |
|----|-----------|-------|----------|--------|
| Q-01 | [Apakah perlu offline mode di fase 1?] | [PIC] | [Tanggal] | Open |
| Q-02 | [Payment gateway mana yang dipakai?] | [PIC] | [Tanggal] | Open |
| Q-03 | [Apakah perlu multi-language (EN/ID)?] | [PIC] | [Tanggal] | Resolved: Hanya ID |
| Q-04 | [Siapa yang handle customer support setelah launch?] | [PIC] | [Tanggal] | Open |
| Q-05 | [Apakah perlu web version di MVP?] | [PIC] | [Tanggal] | Open |
| Q-06 | [Data retention policy berapa lama?] | [PIC] | [Tanggal] | Open |

---

## 17. Changelog

| Versi | Tanggal | Perubahan | Author |
|-------|---------|-----------|--------|
| v1.0 | [DD/MM/YYYY] | Initial draft | [Nama] |
| v1.1 | [DD/MM/YYYY] | [Update tech stack, tambah section X] | [Nama] |

---

## 18. Appendix

### Glossary

| Term | Definisi |
|------|---------|
| MVP | Minimum Viable Product — versi paling minimal yang memberikan nilai ke user |
| PRD | Product Requirements Document — dokumen ini |
| P0/P1/P2/P3 | Priority level — P0 paling kritis, P3 di-skip |
| DoD | Definition of Done |
| RACI | Responsible, Accountable, Consulted, Informed |
| AC | Acceptance Criteria |
| Soft Delete | Record tidak dihapus dari DB, hanya `deleted_at` diisi |
| p95 | Percentile 95 — 95% request lebih cepat dari angka ini |
| Token Rotation | Setiap refresh menghasilkan token baru, token lama langsung invalid |
| PII | Personally Identifiable Information — nama, email, nomor HP, dsb |
| UU PDP | Undang-undang Perlindungan Data Pribadi No. 27 Tahun 2022 (Indonesia) |
| MRR | Monthly Recurring Revenue |

### References
- [Link ke research / competitor analysis]
- [Link ke design brief / Figma]
- [Link ke technical spike / POC]
- [Link ke meeting notes]
- [Link ke related PRDs / specs]
- [Link ke Privacy Policy draft]

---

> **AI Context Note — BACA INI SEBELUM GENERATE KODE:**
>
> Dokumen ini adalah single source of truth untuk project ini.
> Saat generate atau memodifikasi kode, selalu refer ke:
>
> - **Section 6.1** — Tech stack (versi library, framework)
> - **Section 6.3** — Database schema (tabel, kolom, tipe, relasi, index)
> - **Section 6.4** — API contract (format request/response, status code, error code, rate limit headers)
> - **Section 6.5** — Project structure + .env.example
> - **Section 7** — Coding standards (naming, pattern, linting tools)
> - **Section 4.3** — Acceptance criteria per feature
> - **Section 2.3** — MVP boundary (jangan implement yang belum masuk MVP)
> - **Section 10** — Data privacy (jangan log PII, mask sensitive field)
>
> Jangan buat file di luar struktur Section 6.5.
> Jangan pakai tech stack yang tidak ada di Section 6.1 tanpa konfirmasi.
> Semua API response WAJIB pakai format standar di Section 6.4.
> Semua endpoint WAJIB sertakan rate limit response headers.
