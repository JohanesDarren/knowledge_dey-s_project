# HANDOFF — Fitur Template Sertifikat Dinamis (JagoAISchool)

> Status: BELUM SELESAI. Agent lain diminta melanjutkan.
> Project: `D:\1. ASET JAGOAI\2. VIBE CODED\jagoaischool`

---

## 1. TUJUAN (apa yang diminta user)

User punya desain sertifikat PNG yang ingin dijadikan template dinamis. Setiap kali
aplikasi mengeluarkan sertifikat, template ini yang dipakai. Yang harus DINAMIS:

| Field | Sumber data |
|---|---|
| Nama penerima | nama user yang ditetapkan pengguna (users.name) |
| Tanggal terbit | tanggal saat sertifikat diterbitkan (now) |
| Nama kegiatan | judul acara / course yang diikuti (event.title / course.title) |
| Kode/nomor seri sertifikat | unik per pengguna (certNo) |

Yang STATIS (dipertahankan seperti gambar):
- Judul sertifikat & kata-kata lainnya
- Tanda tangan (signature)
- Logo sponsor
- Frame/ornamen desain

---

## 2. LOKASI DESAIN PNG

`D:\1. ASET JAGOAI\11. SCHOOL\TEMPLATE SERTIFIKAT JAMY.png`
- PNG, 3413 × 2630 (landscape, rasio ~1.3:1), 617 KB, RGB.
- Background putih; di tepi kiri ada warna brand merah `#ec272e` (236,39,46).
- Teks di bagian bawah berwarna gelap `#0d0d0d`.

---

## 3. KODE YANG SUDAH ADA (source of truth template)

File: `src/utils/certificateTemplate.ts` (467 baris)

- `CERTIFICATE_TEMPLATE_HTML` = satu konstanta string HTML berisi seluruh desain
  sertifikat saat ini (bukan desain PNG user).
- Desain saat ini: kartu putih 1050×740, navy `#1800ad` + gold `#e8ba00`,
  font Playfair Display + Outfit + Space Mono, corner brackets emas, seal emas
  dengan ribbon, 2 blok tanda tangan (Alex Sterling + mentor).
- `renderCertificateHTML(template, vars)` — substitusi token `{{key}}` → nilai,
  dengan HTML-escape. Token yang didukung: `{{certNo}}`, `{{recipientName}}`,
  `{{titleLine}}`, `{{dateLine}}`, `{{mentorName}}`, `{{mentorRole}}`.
- `eventCertVars(ep, certNo)` — memetakan data event → vars.
- `generateCertificateHTML(ep, certNo)` — wrapper legacy.
- `categoryTemplateHTML(category)` — varian subtitle/lead per kategori
  (Workshop/Seminar/Webinar).
- `escapeHtml()` — aman untuk nilai dinamis.

Pemanggil (server):
- `server/lib/certificates.ts` — import `renderCertificateHTML`, `CERTIFICATE_TEMPLATE_HTML`
  dan render sertifikat course-completion.
- `server/routes/events/acara.routes.ts:181` — render sertifikat event via
  `renderCertificateHTML(tpl.html, eventCertVars(ep, certNo))`.
- Template juga di-seed ke tabel DB `certificate_templates` (kolom `html`), lewat
  migrasi seed `server/db/init.ts`.

Kesimpulan arsitektur: untuk mengganti desain sertifikat, cukup UBAH
`CERTIFICATE_TEMPLATE_HTML` (dan/atau seed DB). Token `{{...}}` sudah dipakai di
semua jalur render, jadi bidang dinamis (nama/tanggal/judul/kode) otomatis jalan
asalkan placeholder tokennya dipertahankan di HTML baru.

---

## 4. BLOKER UTAMA (kenapa belum selesai)

**Model agent TIDAK punya dukungan vision.** `vision_analyze` dan `browser_vision`
keduanya mengembalikan "no vision support", jadi agent tidak bisa MEMBACA desain
PNG user. Ini harus diatasi dulu sebelum template bisa meniru gambar.

Yang SUDAH dicoba:
- `vision_analyze(path)` → gagal (no vision).
- `browser_vision` (setelah buka PNG di browser) → gagal (no vision).
- OCR via tesseract binary → tidak ada binary (apt-get/choco/winget tidak tersedia).
- OCR via `tesseract.js` di browser (CDN jsdelivr) → "Failed to fetch" (worker
  tidak bisa dimuat, kemungkinan CORS/network pada environment sandbox).
- `pip install easyocr` → ter-install di Python313
  (`C:\Users\User\AppData\Local\Programs\Python\Python313\Lib\site-packages`),
  TAPI belum berhasil dijalankan: `python3` di PATH bukan Python313, `python3.13`
  tidak ada di PATH, dan `python3.11` juga tidak. Perlu memanggil interpreter yang
  tepat, misal:
  `C:\Users\User\AppData\Local\Programs\Python\Python313\python.exe`

---

## 5. SARAN LANGKAH AGENT LANJUTAN

Pilihan untuk "melihat" PNG (urut prioritas):
1. **Minta user deskripsi teks** (paling cepat & akurat): semua baris teks yang ada
   di sertifikat (judul, subtitle, nama, kalimat body, tanggal, nomor seri, nama
   & gelar tanda tangan), warna frame/aksen, jenis border/ornamen, posisi logo &
   seal. Lalu bangun HTML dari deskripsi.
2. **Jalankan easyocr** dengan interpreter yang benar:
   `C:\Users\User\AppData\Local\Programs\Python\Python313\python.exe -c "...easyocr..."
   → baca teks PNG. Ini memberi baris teks + posisi koordinat, tapi TIDAK estetika
   (warna/font/ornamen tetap butuh deskripsi user).
3. **Gunakan agent dengan model vision** (kalau tersedia di environment lain)
   untuk benar-benar melihat PNG.

Setelah tahu desainnya:
- Tulis ulang `CERTIFICATE_TEMPLATE_HTML` sesuai desain PNG, pertahankan token
  `{{certNo}}`, `{{recipientName}}`, `{{titleLine}}`, `{{dateLine}}`, `{{mentorName}}`,
  `{{mentorRole}}`.
- Pastikan ukuran kanvas ~ rasio 3413:2630 (~1.298:1) atau sesuaikan A4 landscape.
- Tambahkan field dinamis yang belum ada (mis. `{{sponsorLogo}}` jika sponsor beda
  per event) BILA diperlukan — tapi user bilang logo sponsor statis (dipertahankan),
  jadi cukup pakai logo yang ada di desain.
- Pastikan nomor seri sertifikat unik per pengguna: cek cara `certNo` di-generate
  (di `eventCertVars` / `lib/certificates.ts`) — pastikan formatnya unik per
  penerima (bukan global counter yang bisa bentrok).

---

## 6. CATATAN PENTING (konteks proyek)

- DB: MySQL/Postgres. (cek `server/db` — schema di `server/db/init/schema.ts`,
  migrasi di `server/db/init/postSchema.ts`; ada kolom `certificate_templates.html`).
- Sertifikat di-render server-side → PDF (library HTML→PDF di `server/lib/`).
- Lingkungan: Windows host, git-bash (MSYS), python3.14 default (jangan pakai),
  Python313 punya easyocr ter-install.
- Branch: `main`. Remote: `https://github.com/afdikk/JagoAISchool.git`.
- Jangan commit tanpa izin user (aturan user). Konfirmasi sebelum push.

---

## 7. FILE KUNCI

- `src/utils/certificateTemplate.ts` — template HTML + renderer + vars (UTAMA diubah).
- `server/lib/certificates.ts` — render sertifikat course-completion.
- `server/routes/events/acara.routes.ts` — render sertifikat event.
- `server/db/init.ts` / `postSchema.ts` — seed template ke DB.
- PNG desain: `D:\1. ASET JAGOAI\11. SCHOOL\TEMPLATE SERTIFIKAT JAMY.png`
