# Project Brief (PRD Lite)
<!--
  Template ringan untuk: tugas kuliah, prototype, MVP, hackathon.
  Target pengisian: 30-60 menit.
  Hapus section yang tidak relevan, hapus komentar setelah selesai diisi.
  Versi: 2.0 — Lite Edition
-->

---

## Project Info

| Field | Value |
|-------|-------|
| **Nama Project** | `[NAMA PROJECT]` |
| **Tipe** | `Tugas Kuliah` / `Prototype` / `MVP` / `Hackathon` |
| **Tim** | `[NAMA1, NAMA2, NAMA3]` |
| **Deadline** | `[DD/MM/YYYY]` |
| **Stack Utama** | `[Flutter / React / FastAPI / dll]` |

---

## 1. Problem & Solution

### Problem
<!-- 2-3 kalimat. Spesifik, ada angka atau fakta kalau bisa. -->

[Siapa yang punya masalah ini? Masalahnya apa? Seberapa parah dampaknya?]

### Solution
<!-- 1-2 kalimat. Apa yang dibuat, bukan bagaimana cara teknisnya. -->

[Nama project] adalah [kategori produk] yang membantu [target user] untuk [value utama].

### Target User
<!-- Singkat saja. 3-5 atribut paling relevan. -->

```
Siapa    : [Contoh: Mahasiswa semester 3-6]
Masalah  : [Tidak punya tempat mencatat tugas yang terintegrasi dengan deadline]
Device   : [Android / iOS / Web]
Tech     : [Medium — sudah familiar pakai smartphone]
```

---

## 2. Scope & Features

### Yang Dibuat (In Scope)

| ID | Fitur | Prioritas | Estimasi |
|----|-------|-----------|----------|
| F-01 | [Auth / Login] | Wajib | [1 hari] |
| F-02 | [Fitur utama 1] | Wajib | [2 hari] |
| F-03 | [Fitur utama 2] | Wajib | [2 hari] |
| F-04 | [Fitur pendukung] | Kalau sempat | [1 hari] |
| F-05 | [...] | Kalau sempat | [...] |

> **Prioritas:** `Wajib` = harus ada sebelum demo/submit. `Kalau sempat` = dikerjakan kalau masih ada waktu.

### Yang Tidak Dibuat

- [Fitur X — terlalu kompleks untuk scope ini]
- [Integrasi Y — tidak ada waktu / belum ada akses API]
- [Platform Z — fokus ke satu platform dulu]

---

## 3. Success Criteria

Project dianggap berhasil jika:

- [ ] Semua fitur `Wajib` selesai dan bisa didemokan
- [ ] User bisa menjalankan flow utama dari awal sampai akhir tanpa crash
- [ ] Tidak ada error besar saat demo
- [ ] Data berhasil tersimpan dan ditampilkan kembali
- [ ] [Tambahkan kriteria spesifik project — contoh: akurasi model > 80%, response AI < 5 detik]

---

## 4. User Flow Utama
<!-- Gambar teks sederhana sudah cukup. Tujuannya agar semua tim satu pemahaman. -->

```
[Nama flow — contoh: Alur Penggunaan Utama]

Buka app
  +-- Belum login  --> Login/Register --> Home
  +-- Sudah login  --> Home
                         +-- [Aksi 1] --> [Hasil 1]
                         +-- [Aksi 2] --> [Hasil 2]
                               +-- [Sub-aksi] --> [Hasil]
```

---

## 5. Tech Stack

| Layer | Teknologi | Keterangan |
|-------|-----------|------------|
| **Frontend / Mobile** | [Flutter / React / Next.js] | [Platform target] |
| **Backend** | [FastAPI / Express / Laravel / Firebase] | [REST API / BaaS] |
| **Database** | [PostgreSQL / SQLite / Firestore] | [...] |
| **Auth** | [Firebase Auth / JWT] | [...] |
| **AI (jika ada)** | [OpenAI API / Gemini / Local LLM] | [Model: ...] |
| **Deployment** | [Railway / Vercel / Firebase Hosting / Localhost] | [...] |
| **State Mgmt** | [Riverpod / Provider / Redux] | [Kalau Flutter/React] |

---

## 6. Database Schema

<!-- Cukup tabel utama saja. Tipe data dan relasi wajib ada supaya tidak salah implementasi. -->

```sql
-- Tabel: users
CREATE TABLE users (
    id         UUID / INTEGER  PRIMARY KEY,
    name       VARCHAR(100)    NOT NULL,
    email      VARCHAR(255)    NOT NULL UNIQUE,
    password   VARCHAR(255)    NOT NULL,           -- bcrypt hash
    role       VARCHAR(20)     DEFAULT 'user',
    created_at TIMESTAMP       DEFAULT NOW()
);

-- Tabel: [nama_tabel_utama]
CREATE TABLE [nama_tabel] (
    id          UUID / INTEGER  PRIMARY KEY,
    user_id     [TYPE]          NOT NULL REFERENCES users(id),
    [field_1]   VARCHAR(255)    NOT NULL,
    [field_2]   TEXT            NULL,
    [field_3]   BOOLEAN         DEFAULT false,
    created_at  TIMESTAMP       DEFAULT NOW(),
    updated_at  TIMESTAMP       DEFAULT NOW()
);

-- Tambahkan tabel lain jika perlu
```

**Relasi:**
- `users` → `[nama_tabel]` : one-to-many (satu user punya banyak [entitas])
- `[tabel_a]` → `[tabel_b]` : [one-to-many / many-to-many]

---

## 7. API Endpoints

<!-- Format ringkas. Cukup method, path, deskripsi, dan apakah butuh auth. -->

```
BASE URL: http://localhost:8000/api  (dev)
          https://[domain]/api       (prod/demo)

AUTH
  POST  /auth/register    Daftar akun baru               | Public
  POST  /auth/login       Login, return JWT token         | Public
  POST  /auth/logout      Invalidate token                | Auth

[RESOURCE UTAMA]
  GET   /[resource]       List semua (bisa pakai ?search=) | Auth
  POST  /[resource]       Buat baru                       | Auth
  GET   /[resource]/:id   Detail by ID                    | Auth
  PUT   /[resource]/:id   Update                          | Auth
  DELETE /[resource]/:id  Hapus                           | Auth

[AI ENDPOINT — jika ada]
  POST  /ai/[aksi]        [Deskripsi singkat aksi AI]     | Auth
```

**Standard Response Format:**
```json
// Success
{ "status": "success", "message": "...", "data": {} }

// Error
{ "status": "error", "message": "...", "error_code": "SNAKE_CASE" }
```

---

## 8. Project Structure

```
[project-name]/
├── frontend/               # atau /mobile
│   ├── lib/
│   │   ├── core/           # constants, theme, utils
│   │   ├── data/           # models, repositories
│   │   ├── domain/         # entities, use cases
│   │   └── presentation/   # pages, widgets
│   └── pubspec.yaml
│
├── backend/
│   ├── app/
│   │   ├── api/            # route handlers
│   │   ├── models/         # DB models
│   │   ├── schemas/        # request/response schemas
│   │   └── services/       # business logic
│   ├── main.py
│   └── requirements.txt
│
└── README.md
```

---

## 9. Timeline

<!-- Sesuaikan dengan deadline project. Isi per hari atau per minggu. -->

### Tugas Kuliah / Prototype

| Minggu | Target | PIC |
|--------|--------|-----|
| Minggu 1 | Setup project, DB schema, auth backend | [Nama] |
| Minggu 2 | Core feature 1 (backend + frontend) | [Nama] |
| Minggu 3 | Core feature 2 + integrasi | [Nama] |
| Minggu 4 | Polish, bug fix, dokumentasi, demo prep | Semua |

### Hackathon (contoh 48 jam)
<!-- Hapus sub-section ini kalau bukan hackathon -->

| Waktu | Target | PIC |
|-------|--------|-----|
| Jam 0-4 | Finalisasi ide, bagi tugas, setup repo | Semua |
| Jam 4-12 | Backend core (auth + endpoint utama) | [Nama] |
| Jam 4-12 | Frontend shell + navigation | [Nama] |
| Jam 4-12 | UI design + prototype Figma | [Nama] |
| Jam 12-24 | Integrasi frontend-backend, fitur utama | Semua |
| Jam 24-36 | Fitur tambahan, bug fix, AI integration | [Nama] |
| Jam 36-44 | Polish UI, testing, demo preparation | Semua |
| Jam 44-48 | Dry run demo, deck final, submit | Semua |

---

## 10. Deliverables

<!-- Output yang harus diserahkan saat deadline / demo hari. -->

| Output | Format | Status |
|--------|--------|--------|
| Source Code | GitHub Repository (link: [...]) | Todo |
| Demo App | Link deploy / APK / localhost:port | Todo |
| Laporan / Dokumentasi | PDF / DOCX | Todo |
| Slide Presentasi | PPT / Canva (link: [...]) | Todo |
| Video Demo | MP4 / YouTube | Optional |
| [Output lain sesuai ketentuan] | [...] | [...] |

> Pastikan semua deliverables sudah siap **minimal 1 jam sebelum deadline** —
> jangan submit mepet karena upload sering bermasalah.

---

## 11. Team & Roles
<!-- Hapus section ini kalau solo project -->

| Nama | Role | Tanggung Jawab |
|------|------|----------------|
| [Nama 1] | [PM / Full-stack] | [Koordinasi, backend, integrasi] |
| [Nama 2] | [Frontend / Mobile] | [UI, Flutter/React, state management] |
| [Nama 3] | [UI/UX / Designer] | [Design system, Figma, user flow] |
| [Nama 4] | [AI / Data] | [AI integration, model, data pipeline] |

---

## 12. Acceptance Criteria (Fitur Wajib)
<!-- Cukup untuk fitur Wajib saja. Ini yang jadi checklist sebelum demo. -->

### F-01: Auth
- [ ] User bisa register dengan email + password
- [ ] User bisa login dan dapat token
- [ ] Halaman yang butuh login tidak bisa diakses tanpa token

### F-02: [Fitur Utama 1]
- [ ] [User bisa melakukan aksi X]
- [ ] [Data tersimpan dan muncul kembali setelah reload]
- [ ] [Error ditampilkan kalau input tidak valid]

### F-03: [Fitur Utama 2]
- [ ] [...]
- [ ] [...]

---

## 13. Risiko

<!-- Singkat saja — antisipasi masalah yang paling mungkin terjadi. -->

| Risiko | Solusi / Fallback |
|--------|------------------|
| API third-party belum siap / limit habis | Gunakan mock data / hardcoded response sementara |
| Deploy gagal menjelang demo | Siapkan demo di localhost sebagai backup |
| Fitur utama belum stabil | Fokus ke fitur Wajib, cut fitur "Kalau sempat" |
| Anggota tim tidak bisa hadir saat demo | Rekam video demo sebagai backup |
| AI model lambat / timeout | Tambahkan loading indicator + pesan fallback |
| [Risiko spesifik project] | [Solusi] |

---

## 14. Hackathon — Judging & Demo Plan
> **OPTIONAL — Hapus seluruh section ini jika project bukan hackathon.**

### Kriteria Penilaian

| Kriteria | Bobot | Cara Kami Menjawab |
|---------|-------|-------------------|
| Innovation / Novelty | [X%] | [Apa yang unik dari solusi kami] |
| Technical Implementation | [X%] | [Tech yang dipakai, complexity] |
| Impact / Usefulness | [X%] | [Siapa yang terbantu, seberapa besar] |
| Presentation / Demo | [X%] | [Alur demo yang clean, UI yang rapih] |
| Feasibility | [X%] | [Bisa diimplementasi di dunia nyata] |

### Demo Flow (maksimal [X] menit)

```
[0:00 - 0:30] Opening — perkenalan tim dan problem yang diselesaikan
[0:30 - 1:30] Demo live — tunjukkan fitur utama end-to-end
[1:30 - 2:00] Highlight teknis — arsitektur / AI / hal unik yang dipakai
[2:00 - 2:30] Impact & next steps
[2:30 - dst]  Q&A dari juri
```

**Urutan fitur yang di-demo:**
1. [Login / onboarding]
2. [Fitur utama 1 — yang paling impresif]
3. [Fitur utama 2]
4. [AI feature / highlight teknis — kalau ada]

**Backup Plan kalau ada masalah teknis:**
- Screenshot / video recording sudah siap sebagai fallback
- Data demo sudah di-seed sebelumnya — jangan depend pada input live
- Satu device sudah dalam kondisi siap demo dari awal

---

## 15. Open Questions

| Pertanyaan | Owner | Status |
|-----------|-------|--------|
| [Pakai SQLite atau PostgreSQL?] | [Nama] | Open |
| [Deploy ke mana untuk demo?] | [Nama] | Open |
| [API AI gratis atau butuh billing?] | [Nama] | Open |

---

> **AI Context Note:**
> - Tech stack ada di **Section 5**
> - DB schema ada di **Section 6**
> - API endpoints ada di **Section 7**
> - Project structure ada di **Section 8**
> - Yang wajib selesai ada di **Section 12** (Acceptance Criteria)
> - Project dianggap berhasil kalau **Section 3** (Success Criteria) semua terpenuhi
>
> Jangan implement fitur `Kalau sempat` (Section 2) sebelum semua fitur `Wajib` selesai.
> Section 14 (Hackathon) bersifat opsional — skip kalau tidak relevan.
