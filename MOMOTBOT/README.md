# MOMOTBOT — Indeks Knowledge

Robot/ESP32 project: voice bot berbasis Seeed XIAO ESP32S3 (hardware rakit) + aplikasi pendamping.

## Isi folder

### perancangan-dan-visual/  (sumber: `D:\1. ASET JAGOAI\15. VISUALISASI PROJECT\MOMOT`)
- `PERANCANGAN_XIAO.md` — dokumen perancangan inti: pinout lengkap setiap komponen
  (U1 XIAO ESP32S3, U2 IP2312 charger, BT1 LiPo 2000mAh, M1 layar GC9A01,
  M2 mic INMP441, M3 amp MAX98357A, M4 MPU-6050), keputusan desain,
  daftar komponen + kode.
- `PANDUAN_RAKIT_MOMOT.html` — panduan perakitan langkah-demi-langkah (buka di browser).
- `VISUALISASI_XIAO.html` — visualisasi pin & jalur sambungan (buka di browser).
- `visualisasi/` — 17 diagram PNG/SVG hasil generator:
  `00_peta_lengkap`, `01_pinout_xiao`, `02_daya_baterai`, `03_layar_M1`,
  `04_audio_M2_M3`, `05_mpu_M4`, `06_papan_P1`, dan `panduan/k*.png,L*.png`
  (langkah rakit: U1, BT1, tombol, layar, mic, amp-speaker, daya).

### lomba-IYC-2026/
- `momotbot_essay_english_translated.pdf` — essay momotbot untuk 5th IYC (terjemahan EN).
- `IYC-guideline-alignment.txt` — catatan keselarasan essay dengan guideline IYC
  (tema, kategori penilaian).

## Status (13 Nov 2026)

- Hardware: perancangan + panduan rakit selesai; fisik sedang dirakit
  (standup harian: "lanjut rakit Momot", "ganti ESP MomotBot", "benerin solderan momot").
- Aplikasi: belum ada repo kode aplikasi/firmware di `D:\1. ASET JAGOAI`.
  Sesuai percakapan, pengembangan aplikasi momot berjalan paralel (12 Nov:
  "lanjut rakit Momot dan paralel ngerjain aplikasinya") — kode belum di-commit
  ke folder aset. Kalau repo aplikasi dibuat, taruh di sini sebagai
  `MOMOTBOT/aplikasi/` dan update indeks ini.

## Terkait lain

- ESP pengganti (ganti ESP MomotBot, 11 Nov) → detail di dokumen perancangan
  (keputusan "Seeed XIAO ESP32S3 menggantikan PCB lama momot-s3/WROOM").
- IoT hama (rakit IoT hama, 4–13 Nov) — project terkait (sensor pertanian),
  bukan bagian momotbot; belum ada folder khusus di aset.
