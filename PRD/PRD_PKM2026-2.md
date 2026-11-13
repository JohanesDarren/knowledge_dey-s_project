# Product Requirements Document (PRD)
<!--
  PKM 2026-2 — Sukamenak Studio
  Sumber isi: 4 halaman catatan tangan Darren (sumber utama, segala yang tidak
  ada di catatan ditandai [ASUMSI] / [TBD]) + 2 revisi Darren:
  (1) hanya 2 peran admin/creator, (2) semua layanan gratis, (3) acuan app bumd_vibecontent.
-->

---

## Document Info

| Field | Value |
|-------|-------|
| **Project Name** | `Sukamenak Studio` — kode project: `PKM 2026-2` |
| **Version** | `v3.0` |
| **Status** | `Draft` |
| **Author** | `Darren` |
| **Team** | `Darren, Haykal, Aqila, Anggi` |
| **Created** | `30/10/2026` |
| **Last Updated** | `30/10/2026` |
| **Target Launch** | `31/01/2027` — [ASUMSI] |
| **Reference App** | `bumd_vibecontent` (VibeContent) |

---

## 1. Konsep (dari catatan hal. A)

> "The App would be like a platform that provides AI generated content
> (social media post, poster, banner, public services announcement, etc.)"

Platform AI content generator berbasis **template prompt + image generation**.
Nilai utama produk adalah **core prompt yang tersembunyi dari pengguna** — pengguna
cukup mengisi slot/remarks sederhana, sistem yang merangkai prompt final di server.
Aplikasi web (React), semua layanan gratis, tanpa langganan/paywall.

**Positioning:** "Sukamenak Studio adalah platform AI content generator untuk
organisasi dan UMKM yang ingin materi visual layak pakai tanpa belajar prompt
engineering — karena prompt kelas produksinya sudah disiapkan platform."

| Untuk | Masalah | Kami menawarkan | Tidak seperti | Karena |
|-------|---------|-----------------|---------------|--------|
| Staf humas / pengurus | Tidak bisa prompt, hasil AI tidak konsisten | Template + core prompt tersembunyi | Canva / Midjourney / DALL·E | Hasil terkunci ke referensi via image-to-image |
| UMKM | Butuh foto produk & poster tanpa fotografer | Template produk siap pakai | Generator generik | Konsisten antar-generate, teks dari aplikasi bukan model |
| Pemula | Bingung menulis prompt | Tutorial + Prompt Advisor | Dokumentasi teknis Inggris | Bahasa Indonesia, dari "what to do" sampai breakdown visual |

---

## 2. Peran & Pembagian Kerja

**Hanya 2 peran** — aplikasi dibagi per peran, bukan per fitur:

| Peran | Penjelasan |
|-------|-----------|
| **creator** | Pengguna utama: memilih template, mengisi slot/remarks, generate, download, belajar dari tutorial |
| **admin** | Operator platform: menyediakan setting, mengelola model LLM, user management, log proses generasi, library referensi, kurasi galeri |

| Lapisan kerja | Penanggung jawab |
|---------------|-----------------|
| Frontend (UI creator + UI admin) | Anggi |
| Backend (API, prompt engine, pipeline AI, DB) | Haykal |
| Testing & QA | Darren + Aqila |

Aturan akses (server-side, `requireRole`):
- Register publik selalu `creator`; admin dibuat lewat seed/CLI.
- Creator: generate, upload referensi sendiri, lihat/unduh hasil sendiri, baca tutorial.
- Admin: semua milik creator + user management, model management, core prompt
  (write-only), template & slot, library referensi, setting global, content policy,
  log generasi + trace, kurasi galeri, audit log.
- Core prompt tidak pernah bisa dibaca siapa pun lewat API — termasuk admin.

---

## 3. Core Features (dari catatan hal. A, urutan asli dipertahankan)

| ID | Fitur | Peran | Keterangan |
|----|-------|-------|-----------|
| F-01 | **Gallery prompt** → templated prompt dengan hasilnya | creator | **Disediakan dari aplikasi** (admin/seed), creator hanya membaca; kartu = hasil + prompt aman (`display_prompt` = slot + remarks saja); setiap item menautkan template |
| F-02 | **Customize Template Prompt** | creator | Form dinamis dari slot template + remarks bebas + pilihan subjek (product/human model) |
| F-03 | **Prompting Tutorial** | creator | Struktur: daftar → halaman → section; menjawab "what to do", "do & don't", membantu beginner |
| F-04 | **Prompting Education for Image Generating** | creator | Section khusus membedah "how to create this kind of visual / style / color / gradient / angle" + fragmen prompt siap salin |
| F-05 | **Text to Image Service** | creator | Jalur alternatif: tanpa referensi |
| F-06 | **Image to Image Service** | creator | **Jalur utama** — "more valuable and simple"; referensi dikirim sebagai gambar |
| F-07 | **Setting** → restrictions & content | admin | Bahasa (`id`/`en`), limit, blocked terms, insert references, brand identity — dikelola admin, bukan creator |
| F-08 | **Prompt Advisor** (dari breakdown t2i, hal. A) | creator | User boleh paste prompt dari LLM lain; LLM menyarankan versi lebih jelas & **compact** — "how compact your prompt", bukan "how long" |
| F-09 | Autentikasi + gate peran | system | Email + password; JWT access 60m + refresh 7d rotation |
| F-10 | Riwayat generasi + download | creator | Status job async per tahap; watermark bisa dimatikan admin |

**Admin (layanan pendukung, sesuai revisi Darren):**

| ID | Fitur | Keterangan |
|----|-------|-----------|
| F-11 | Dashboard | Penggunaan, biaya, error, status model |
| F-12 | User management | Buat/nonaktifkan, ubah peran, reset password, limit per user |
| F-13 | Model LLM management | Per kemampuan (vision/text/t2i/i2i), set default transaksional, aktif/nonaktif, test, biaya — **tanpa deploy** |
| F-14 | Core prompt management | Write-only, berversi, validasi jumlah blank; test render dengan `[HIDDEN]` |
| F-15 | Template & slot management | CRUD template, slot, zona teks; publish tanpa deploy |
| F-16 | Library referensi | Upload + role (product/human_model/font/color/lighting/pose/background/style) + consent_note untuk foto manusia; bisa dipakai creator tanpa upload ulang |
| F-17 | Setting global + brand identity | Bahasa, batas harian (anti-abuse, bukan komersial), watermark, logo/palet/font/disclaimer |
| F-18 | Content policy | Blocked terms, moderation level, disclaimer per kategori (wajib untuk `psa`) |
| F-19 | Log generasi + trace proses | Semua generasi; timeline per tahap (analysis/compose/generate), durasi, biaya, error; export CSV tanpa prompt |
| F-20 | Kurasi galeri + audit log | Tambah item dari generasi contoh, featured, sembunyikan; catatan aksi admin |

**Yang sengaja TIDAK dibangun:** monetisasi/paywall/billing (semua gratis — biaya
model ditanggung operator, batas harian hanya anti-penyalahgunaan), alur approval
(hanya status arsip milik creator), peran ketiga, mobile native, video/audio,
fine-tuning, marketplace template, multi-bahasa UI.

---

## 4. Break-down (dari catatan hal. A & B, transkrip setia)

### Text to Image
- ↳ **Freely as same as human prompt** — user bisa menulis prompt bebas.
- ↳ Juga bisa **customize Templated Prompt** dan mengisi blank space yang templated punya.
- ↳ User bisa memakai prompt buatan sendiri dari LLM lain (open-source) — bisa copy-paste,
  tetapi ada saran dari LLM kami agar **lebih jelas dan compact**
  (text-to-image menilai *"how compact your prompt"*, bukan *"how long your talking"*).

### Image to Image
- ↳ Tipe ini **more valuable and simple**.
- ↳ Lebih baik pakai model yang punya **image-to-image skill**, daripada text-to-image.
- ↳ **Choices:**
  - product only / human model
  - **prompt** → berbeda untuk setiap reference
  - **concept** → blank space yang diisi template

### Flow Image Generating

```
┌──────────┐   → pakai model vision-skilled (contoh: gemini flash)
│ Analysis │
└────┬─────┘
     ↓
┌──────────┐   → diinput manusia (contoh: "add red color to...")
│  Prompt  │
└────┬─────┘
     ↓
┌───────────┐  → pakai image-to-image model
│   Image   │    ↳ contoh termurah: seedream (old version)
│   Model   │
└───────────┘
```

Implementasi flow ini menjadi pipeline satu job:
`validate → analysis (vision per referensi) → compose (deterministik) → image (i2i) → selesai`.
Maksimum **2 layer model** per generasi (vision + image); compose tidak memanggil LLM.

---

## 5. Arsitektur Prompt (dari catatan hal. C — 9 poin asli)

| # | Catatan asli | Implementasi |
|---|--------------|--------------|
| 1 | Build our original **core prompt** for template or even image to image service | Tabel `core_prompts` — satu master prompt per kombinasi subjek × jenis publikasi |
| 2 | Core prompt must be **hidden** from user, **it's our main value** | Enkripsi AES-256-GCM di DB; tidak pernah dikirim ke client, log, error, atau bundle frontend; diuji automated (`prompt-leak.spec.ts`) |
| 3 | Prompt from human execute akan dibandingkan dengan core prompt, sistem otomatis menambahkan input manusia sebagai **remarks** dan memasukkannya ke **blank space** | Template memakai blank `___` yang diisi berurutan; `SLOT_HINTS` deterministik memetakan remarks → blank; `sanitizeRemark()` membuang upaya injeksi |
| 4 | Core prompt unshown, tapi user bisa menambah remarks di dalamnya | Creator hanya melihat slot + preview ringkasan manusiawi; bahkan admin hanya write-only |
| 5 | Use **free model for testing** | Katalog model testing di §7, dikelola lewat panel admin (`model_configs`) |
| 6 | Core prompt **tanpa tambahan** dari human execute tetap cukup untuk generate | Compose tanpa remarks tetap menghasilkan prompt valid (diuji unit test) |
| 7 | Gallery prompt should **shows itself result** | `gallery_items` = hasil + `display_prompt` (slot + remarks saja); disediakan dari aplikasi |
| 8 | Tutorial meng-cover "what to do", "do & don't", dan semuanya yang membantu beginner | F-03: minimal 6 tutorial |
| 9 | Satu section khusus yang breakdown "how to create this kind of visual / style / color / gradient / angle" | F-04: tabel `visual_breakdowns` per aspek + fragmen prompt |

**Aturan teknis yang diwarisi dari `bumd_vibecontent`** (karena pola core prompt
tersembunyi sudah terbukti di sana):
1. Referensi dikirim ke model i2i **sebagai gambar** (multipart, field `images`, semua
   referensi) — bukan hanya dideskripsikan; respons menyimpan `used_reference_image`
   agar UI jujur ("Referensi: Dipakai langsung (2)" vs "Teks saja").
2. Pilihan subjek butuh **larangan negatif** di prompt: product → "no human, no face,
   no hands"; human model → "exactly one human model, no additional people".
3. Setiap blank menyebut asal elemennya: "colour taken from the colour reference", dst.;
   vision ditanya "extract ONLY X, ignore the rest" supaya tiap referensi menyumbang
   elemen yang berbeda.
4. **Model tidak bisa menulis teks** — jangan pernah minta model menulis judul/CTA;
   teks asli dari slot ditempel aplikasi (`sharp`/SVG) pada zona kosong yang disiapkan
   core prompt (zona disebut "flat empty colour field", tanpa kata text/typography/headline).
5. Bila user memilih nilai eksplisit (mis. warna), timpa blank terkait — jangan hanya
   menambah kalimat penekanan di akhir prompt.
6. Vision gagal → slot memakai default, generate tetap jalan (degraded, dicatat di log).

---

## 6. Tech Stack (dari catatan hal. D)

> "Using react for the framework support with node.js and postgresql as database."

| Layer | Teknologi |
|-------|-----------|
| Frontend | React 19 + Vite + TypeScript, Tailwind 4, TanStack Query, React Hook Form + Zod |
| Backend | Node 22 + Express 5 + TypeScript, Zod |
| Database | PostgreSQL 16 (`pg` + SQL mentah, migration `node-pg-migrate`) |
| Queue & cache | BullMQ + Redis (job generate async, retry, rate limit) |
| Storage | S3-compatible (MinIO lokal / R2) + `sharp` (thumbnail, strip EXIF, tempel teks) |
| Auth | JWT + bcrypt (cost 12) |
| Monitoring | pino (JSON log) + Sentry |
| Deploy | VPS + Docker Compose + Nginx + PM2 · `sukamenak.org` + `api.sukamenak.org` |
| CI/CD | GitHub Actions: lint + typecheck + test + build → staging → production |
| Testing | Vitest, Supertest, Playwright, k6 |

**Tabel database (14):** `users`, `refresh_tokens`, `core_prompts`, `templates`,
`template_slots`, `text_zones`, `reference_assets`, `model_configs`, `app_settings`,
`brand_identities`, `content_policies`, `usage_counters`, `generations`,
`generation_events` · pendukung: `gallery_items`, `user_prompts`,
`prompt_improvements`, `tutorials`, `tutorial_sections`, `visual_breakdowns`,
`audit_logs`. Semua UUID PK, snake_case, soft delete, audit fields. **Tanpa tabel
billing/langganan.**

Kolom kunci: `core_prompts.body_ciphertext` (SECRET), `core_prompts.blank_count`,
`generations.final_prompt_ciphertext` (SECRET), `generations.used_reference_image`,
`generations.composited_text`, `generation_events.stage/status/duration_ms/cost_usd`,
`model_configs.is_default/cost_per_call` (satu default per capability).

---

## 7. Model Testing (dari catatan hal. D)

> "for testing can use" — semua model di bawah adalah kandidat testing; produksi
> dipilih setelah benchmark, dikelola admin lewat `model_configs`.

| Capability | Model |
|-----------|-------|
| Vision-skilled | `deepseek-v4.1-flash` (fallback: `gemini flash`) |
| Text to image | `gemini nano banana 2` |
| Image to image | `dall-e 3` · `flux.1 (schnell/dev)` · `stable diffusion` · `qwen-image` · `deepfloyd if` · `imagen (pytorch)` |
| Image to image (default termurah) | `seedream` (old version) — "cheapest choice" |

API key disimpan di environment; panel admin hanya menyimpan nama variabel + status.

---

## 8. API (ringkas — format response standar: `{status, message, data}` / `{...meta}` / error `{status, message, error_code, errors}`)

| Endpoint | Peran | Keterangan |
|----------|-------|-----------|
| `POST /auth/register` · `/auth/login` · `/auth/refresh` · `/auth/logout` | publik/any | Register selalu creator |
| `GET/PATCH /me` | any | Profil + role + sisa batas harian |
| `GET /templates` · `/templates/:slug` | publik | Metadata + slots + contoh referensi — **tanpa field prompt apapun** |
| `GET /gallery` | any | Item galeri (baca saja) |
| `POST /generations` → **202** | creator | Validasi → policy → limit → consent → queue; body: mode, template_id, publication, subject, slot_values, remarks, reference_images[{role, asset_id/url}], consent_confirmed |
| `GET /generations/:id` (polling 2s) · `GET /generations` · `DELETE /generations/:id` | creator | Status + progress_step (`analysis/compose/generate/done`); tanpa prompt/analysis mentah |
| `POST /prompts/improve` · `/prompts/analyze` · CRUD `/prompts` | creator | Advisor + import prompt LLM lain + prompt library pribadi |
| `GET /tutorials` · `/tutorials/:slug` | any | Sections + visual_breakdowns |
| `GET /health` · `/meta/version` | publik | DB/redis/storage/queue healthy |

**Admin (`/api/v1/admin/*`, semua `requireRole('admin')`):**

| Endpoint | Keterangan |
|----------|-----------|
| CRUD `/admin/users` (+ reset-password, revoke-sessions) | User management; larangan nonaktifkan diri sendiri |
| CRUD `/admin/models` (+ set-default, test) | Model LLM management tanpa deploy |
| `/admin/core-prompts` (write-only, versions, test-render) | Isi tidak pernah dikembalikan |
| CRUD `/admin/templates` (+ slots, text-zones, publish) | Publish butuh core prompt aktif |
| CRUD `/admin/references` | Library referensi (consent_note wajib untuk human_model) |
| `GET/PATCH /admin/settings` · `/admin/brand-identity` · `/admin/policy` | Setting global |
| `GET /admin/generations` · `/:id` (+ flag, export.csv) | Log + trace per tahap |
| `GET/POST/PATCH/DELETE /admin/gallery` | Kurasi galeri (satu-satunya jalur membuat item) |
| `GET /admin/audit` | Audit log read-only |

**Error code utama:** `VALIDATION_ERROR`, `EMAIL_EXISTS`, `INVALID_CREDENTIALS`,
`FORBIDDEN`, `ACCOUNT_INACTIVE`, `TOO_MANY_REFERENCES`, `CONTENT_POLICY_VIOLATION`,
`CONSENT_REQUIRED`, `DAILY_LIMIT_REACHED`, `RATE_LIMIT_EXCEEDED`, `NO_MODEL_AVAILABLE`,
`BLANK_SLOT_MISMATCH`, `UNKNOWN_PLACEHOLDER`, `CORE_PROMPT_REQUIRED`, `JOB_TIMEOUT`.

---

## 9. Keamanan, Privasi & Batas

- **Core prompt = rahasia dagang:** enkripsi at-rest, DTO allowlist (bukan blacklist),
  dilarang muncul di response/log/error/bundle galeri; `prompt-leak.spec.ts` (response
  + scan bundle `dist/assets/*.js`) wajib hijau sebelum merge `main`.
- **RBAC:** semua route admin di balik middleware; user nonaktif langsung ditolak.
- **UU PDP 27/2022:** foto manusia butuh consent checkbox (tidak pre-checked) + catatan
  izin di library; EXIF/GPS di-strip; retensi foto manusia 7 hari, prompt/remarks 90 hari;
  hak akses/koreksi/hapus/export via `/me/*`; privacy policy + ToS tersedia.
- **Batas anti-penyalahgunaan (bukan komersial):** rate limit 60 req/menit/IP,
  10 job/menit/user, batas harian per creator (default [TBD], bisa di-override admin
  per user). Job gagal tidak mengurangi batas. Pesan: "Batas harian tercapai. Hubungi admin."
- **Logging:** setiap request + setiap tahap generasi + aksi admin tercatat; dilarang
  log prompt, password, token, API key, PII mentah.
- **Deploy verification:** health 200 + hash asset baru + grep string fitur di bundle
  yang disajikan (pelajaran dari VibeContent: "ACTIVE" ≠ rilis berjalan).

---

## 10. Metrik & Timeline

**Metrik utama:** registered creator (target 30 hari: 50), generasi sukses (150),
success rate > 85%, `used_reference_image` > 80%, poster dengan teks composite 100%,
activation rate > 60%, prompt leak = 0, biaya rata-rata per generasi < Rp 1.500,
waktu admin ganti model < 2 menit tanpa deploy, mendiagnosis 1 generasi gagal < 5 menit.

**Teknis:** API p95 < 500ms (non-AI), job i2i p95 < 45 detik, compositing p95 < 1,5 detik,
maks 2 layer model, coverage backend unit > 70%, uptime > 99%.

| Phase | Deliverable | Durasi |
|-------|------------|--------|
| 0 | Setup: repo, CI, docker-compose, DB, staging, seed admin + template pertama | 1 minggu |
| 1 | MVP: auth/RBAC, prompt engine, pipeline i2i + compositing teks, panel admin inti, tutorial | 5 minggu |
| 2 | Beta: 20 tester, bugfix, tuning core prompt, benchmark model | 3 minggu |
| 3 | Launch production + monitoring + slide/laporan PKM | 2 minggu |

Sprint (task tanpa PIC — penanggung jawab mengikuti lapisan di §2):

| Sprint | Isi |
|--------|-----|
| 1 Setup | Monorepo, docker-compose (pg/redis/minio), boilerplate BE & FE, migration, CI, staging, draft tutorial |
| 2 Auth + Composer Engine | Auth + `requireRole`, crypto AES-256-GCM, `PromptComposer` (fill blanks + `sanitizeRemark`), API templates/gallery, FE login + gallery, seed 5 template + 4 core prompt |
| 3 Pipeline i2i + Compositing | Storage + sharp, model registry + adapters, multipart `images` + fallback + `used_reference_image`, analysis per slot + degraded, **compositor teks**, worker BullMQ, FE composer + progress + result, benchmark model |
| 4 Panel Admin Inti | API admin: users, models, templates+slots+text_zones, references, settings+policy; FE dashboard, user & model manager, template editor; test RBAC |
| 5 Core Prompt Admin + Log + Tutorial | API: core prompts (write-only), generation logs + export, audit, advisor, kurasi galeri; FE: core prompt manager, logs, settings, tutorial; seed 10 template; `prompt-leak.spec.ts` |
| 6 Beta | 20 tester, SUS + wawancara, bugfix, tuning prompt, dokumentasi, slide PKM |
| 7 Launch | Deploy production, smoke test, backup drill, privacy policy + ToS, demo |

---

## 11. Risiko Utama

| Risiko | Mitigasi |
|--------|----------|
| Core prompt bocor (API/log/error/bundle) | Enkripsi, DTO allowlist, leak test wajib CI, review keamanan |
| Model menulis teks rusak di poster | Compositing teks wajib; prompt tanpa kata text/typography/headline; verifikasi vision |
| Referensi tidak benar-benar dipakai | Multipart `images`, semua referensi, `used_reference_image` jujur + badge UI |
| Biaya API tidak terkendali (layanan gratis) | Batas harian, cost tracker per job, default model termurah, alert biaya |
| Kualitas model murah tidak layak | Benchmark 5 model, tuning core prompt, siap naik model |
| Model deprecated / provider down | Adapter per provider, fallback via priority, hasil tersimpan untuk demo |
| Consent foto manusia (UU PDP) | Consent wajib, retensi 7 hari, takedown procedure |
| Admin lockout | Larangan nonaktifkan diri sendiri; minimal 2 akun admin |
| Scope creep | PRD freeze; fitur baru masuk backlog |
| Kualitas turun karena prompt bahasa Indonesia | Core prompt bahasa Inggris; UI & tutorial Indonesia |

---

## 12. Definition of Done

**Fitur:** semua AC terpenuhi · unit + integration test lulus · `prompt-leak` + `rbac`
hijau · tested di staging (desktop + mobile) · direview · merge ke `develop`.
**Khusus AI:** perubahan core prompt diuji dengan generate nyata + verifikasi vision
("ada huruf rusak? ada manusia di mode product?") · layer model ≤ 2 ·
`used_reference_image` dilaporkan jujur.
**Release:** DoD semua P0 · load test lulus · security review · rollback plan teruji ·
monitoring aktif · privacy policy + ToS tayang · ≥ 10 template + 6 tutorial published ·
≥ 2 akun admin · backup & restore drill selesai.

---

## 13. Open Questions

| ID | Pertanyaan | Owner | Status |
|----|-----------|-------|--------|
| Q-01 | Model i2i produksi setelah benchmark? (seedream lama vs flux vs qwen) | Darren + Haykal | Open |
| Q-02 | t2i tetap P0, atau cukup i2i saja di MVP? | Darren | Open |
| Q-03 | Batas harian default: 20/hari atau 10/hari? | Darren | Open |
| Q-04 | Creator boleh mempublikasikan ke galeri? | Darren | **Resolved: galeri disediakan aplikasi; creator hanya membaca** |
| Q-05 | Desain UI final (Figma) + palet | Aqila + Anggi | Open |
| Q-06 | Domain final: `sukamenak.org`? | Darren | Open |
| Q-07 | Watermark aktif di MVP? | Aqila | Open |
| Q-08 | Bahasa core prompt: Inggris penuh? | Haykal | Resolved: Inggris |
| Q-09 | Pembagian peran: FE Anggi, BE Haykal, Testing Darren + Aqila | Darren | Resolved (per lapisan, bukan per fitur) |

---

## 14. Seed Konten Awal

| # | Template | Kategori | Mode | Subjek |
|---|----------|----------|------|--------|
| 1 | Poster Promo Produk | poster | i2i | product |
| 2 | Poster Kegiatan Organisasi | poster | both | product |
| 3 | Banner Pengumuman Layanan Publik | psa | both | product |
| 4 | Konten Feed Produk (4:5) | social_post | i2i | product |
| 5 | Story Promo (9:16) | social_post | i2i | product |
| 6 | Foto Produk Latar Putih | product_shot | i2i | product |
| 7 | Foto Produk Gaya Hidup | product_shot | i2i | product |
| 8 | Model Manusia — Studio | human_model | i2i | human_model |
| 9 | Model Manusia — Outdoor | human_model | i2i | human_model |
| 10 | Ucapan Selamat / Greeting | social_post | both | product |

Final ditentukan di Sprint 2 & 5 setelah benchmark model (Q-01).

---

## 15. Traceability — Catatan Tangan → PRD

| Catatan | Lokasi |
|---------|--------|
| Hal. A: PKM 2026-2, tim, platform AI generated content | Document Info, §1 |
| Hal. A: 7 core features | §3 (F-01…F-07, urutan asli) |
| Hal. A: breakdown t2i (freely / fill blanks / import + compact) | §4 Text to Image, F-08 |
| Hal. B: breakdown i2i (valuable, model i2i, choices product/human, prompt per reference, concept = blank space) | §4 Image to Image, F-06, §5 #3 |
| Hal. B: Flow Analysis → Prompt → Image Model (gemini flash, seedream termurah) | §4 Flow, §7 |
| Hal. C: 9 poin (core prompt hidden, remarks → blank space, core prompt sendiri cukup, free model testing, gallery shows result, tutorial do&don't, breakdown visual) | §5 poin 1–9 |
| Hal. C: subdomain `sukamenak.org`; pembagian peran tim | §6, §2 |
| Hal. D: React + Node.js + PostgreSQL; model testing | §6, §7 |
| Revisi: 2 peran admin/creator, admin = operator | §2, §3 |
| Revisi: semua gratis, tanpa langganan | §1, §3 non-goals, §9 |
| Revisi: acuan `bumd_vibecontent` | §5 aturan teknis, §9 deploy |
| Revisi: galeri dari aplikasi; PIC per peran bukan per fitur | §3 F-01/F-20, §2, §10 |

---

## 16. Changelog

| Versi | Tanggal | Perubahan | Author |
|-------|---------|-----------|--------|
| v1.0 | 30/10/2026 | Draft pertama dari catatan tangan + template PRD_FULL | Darren |
| v2.0 | 30/10/2026 | 2 peran (admin/creator), monetisasi dihapus, admin operator platform, acuan bumd_vibecontent | Darren |
| v2.1 | 30/10/2026 | PIC per peran (bukan per fitur), galeri disediakan aplikasi | Darren |
| v3.0 | 30/10/2026 | **Complimized**: PRD dipadatkan agar sepenuhnya mengikuti 4 halaman catatan tangan sebagai sumber utama — urutan core features asli dipertahankan, breakdown t2i/i2i dan flow dipertahankan apa adanya, 9 poin arsitektur hal. C jadi inti §5, stack & model hal. D jadi §6–7. Semua revisi Darren (2 peran, gratis, galeri dari aplikasi, per-lapisan) tetap berlaku. Bagian yang tidak ada di catatan dipangkas jadi ringkas atau ditandai [ASUMSI]/[TBD] | Darren |

---

> **AI Context Note — BACA SEBELUM GENERATE KODE:**
> 1. 4 halaman catatan tangan (§1, §3–§5, §7) adalah sumber kebenaran konsep; jangan
>    menambah fitur yang tidak ada di sana tanpa persetujuan Darren.
> 2. Core prompt tidak pernah dikirim ke client/log/error/bundle — termasuk ke admin.
> 3. Maksimum 2 layer model; compose deterministik tanpa LLM.
> 4. Referensi dikirim sebagai gambar (multipart `images`, semua referensi).
> 5. Jangan minta model menulis teks; teks ditempel aplikasi.
> 6. Tidak ada fitur/tabel/endpoint monetisasi — semua gratis.
> 7. Route `/api/v1/admin/*` wajib `requireRole('admin')` di server.
> 8. Pembagian kerja per lapisan: FE Anggi, BE Haykal, Testing Darren + Aqila.
