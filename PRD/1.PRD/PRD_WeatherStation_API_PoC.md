# Product Requirements Document (PRD)

# Weather Station API Proof of Concept (PoC)

**Version:** 0.1\
**Status:** Draft

------------------------------------------------------------------------

# 1. Overview

## 1.1 Background

Proyek ini **bukan bertujuan membuat aplikasi monitoring penuh**.

Tahap pertama hanya melakukan **Proof of Concept (PoC)** untuk
memastikan apakah data dari Weather Station Ecowitt WS2320CE dapat
diambil (grab) melalui API dan digunakan oleh aplikasi pihak ketiga.

Keberhasilan PoC ini akan menjadi dasar sebelum pengembangan dashboard
monitoring dilakukan.

------------------------------------------------------------------------

# 2. Objective

Tujuan utama:

-   Memastikan WS2320CE berhasil terhubung ke Internet.
-   Memastikan data berhasil dikirim ke Ecowitt Cloud.
-   Memastikan API Ecowitt dapat diakses.
-   Memastikan data dapat diambil menggunakan Node.js.
-   Memastikan data dapat ditampilkan di React.
-   Mendokumentasikan seluruh alur integrasi.

------------------------------------------------------------------------

# 3. Scope

## In Scope

-   Konfigurasi WS2320CE
-   Koneksi WiFi
-   Registrasi Ecowitt
-   Mendapatkan API Key
-   Mengambil data realtime
-   Menampilkan JSON
-   Menampilkan data sederhana di React

## Out of Scope

-   Dashboard lengkap
-   Database
-   Login
-   Multi user
-   Multi station
-   Notifikasi
-   Export data
-   Machine Learning
-   Mobile App

------------------------------------------------------------------------

# 4. Success Criteria

PoC dianggap berhasil apabila:

-   Console online.
-   Device muncul di Ecowitt.
-   API mengembalikan HTTP 200.
-   JSON dapat dibaca Node.js.
-   React menampilkan data realtime.

------------------------------------------------------------------------

# 5. Architecture

``` text
WS2320CE
    │
433 MHz
    │
Console
    │
WiFi
    │
Ecowitt Cloud
    │
REST API
    │
Node.js
    │
React
```

------------------------------------------------------------------------

# 6. Deliverables

-   API Key
-   Endpoint yang berhasil dipanggil
-   Sample JSON Response
-   Node.js test script
-   React test page
-   Dokumentasi setup

------------------------------------------------------------------------

# 7. Tech Stack

  Layer             Technology
  ----------------- -------------------
  Backend           Node.js + Express
  Frontend          React + Vite
  HTTP Client       Axios
  Testing           Postman
  Runtime           Node.js 22
  Version Control   Git

------------------------------------------------------------------------

# 8. Workflow

1.  Setup Weather Station
2.  Hubungkan WiFi
3.  Register Ecowitt
4.  Generate API Key
5.  Test API dengan Postman
6.  Test menggunakan Node.js
7.  Kirim data ke React
8.  Verifikasi hasil

------------------------------------------------------------------------

# 9. Risks

-   Device belum sinkron dengan cloud.
-   API Key salah.
-   Internet tidak stabil.
-   Rate limit API.
-   Firmware tidak mendukung endpoint tertentu.

------------------------------------------------------------------------

# 10. Next Phase

Jika PoC berhasil maka proyek dilanjutkan ke:

-   Backend Production
-   Database
-   Dashboard Monitoring
-   History Data
-   Multi Device
-   Notification
