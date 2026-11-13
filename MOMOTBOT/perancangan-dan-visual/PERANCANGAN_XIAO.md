# Perancangan Momot — Seeed XIAO ESP32S3

Dokumen ini menjelaskan **setiap kaki setiap komponen**: dari mana ke mana.
Kalau sebuah kaki tidak dipakai, ditulis "tidak disambung".

PCB lama (`pcb/momot-s3`, untuk modul WROOM) **tidak dipakai**. Semua
sambungan dibuat dengan kabel dan satu potong PCB lubang kecil sebagai
papan bantu.

---

## 1. Keputusan akhir

| Hal | Pilihan |
|---|---|
| Otak | Seeed XIAO ESP32S3 (8 MB flash, 8 MB PSRAM), antena U.FL terpasang |
| Upload dan Serial Monitor | USB-C di XIAO |
| Pengisian baterai | Modul IP2312 (USB-C sendiri), tegangan penuh 4,2 V |
| Baterai | LiPo 1S 3,7 V 2000 mAh dengan BMS, tersambung tetap ke IP2312 |
| Saklar | Di antara IP2312 dan seluruh Momot; baterai tetap terisi saat OFF |
| Baterai masuk ke XIAO | Lewat **pad BAT+ / BAT−** di bawah XIAO (bukan pin 5V) |
| Daya amplifier | VBAT (setelah saklar) + elco 100 µF |
| Daya layar, mic, MPU | Pin 3V3 XIAO |
| Audio | Mic dan amplifier berbagi BCLK dan WS (satu port I2S dupleks) |
| Tombol bicara | Tombol **B** bawaan XIAO |

---

## 2. Daftar komponen dan kodenya

Kode di kolom pertama dipakai di seluruh dokumen.

| Kode    | Komponen                                 | Jumlah kaki yang dipakai                          |
| ------- | ---------------------------------------- | ------------------------------------------------- |
| **U1**  | Seeed XIAO ESP32S3                       | 16 (11 sinyal + 3V3 + GND + BAT+ + BAT− + antena) |
| **U2**  | Modul pengisi IP2312                     | 2 pad: B+, B− (USB-C untuk mengisi)               |
| **BT1** | Baterai LiPo 2000 mAh (BMS di dalam)     | 2 kabel: + merah, − hitam                         |
| **SW1** | Saklar geser SPDT (3 kaki)               | 2 dari 3 kaki                                     |
| **R1**  | Resistor 100 kΩ 1%                       | 2                                                 |
| **R2**  | Resistor 100 kΩ 1%                       | 2                                                 |
| **C1**  | Kapasitor keramik 100 nF (tulisan `104`) | 2                                                 |
| **C2**  | Elco 100 µF 16 V                         | 2 (+ dan −)                                       |
| **M1**  | Layar GC9A01 1,28" bulat                 | 7 atau 8                                          |
| **M2**  | Mikrofon INMP441                         | 6                                                 |
| **M3**  | Penguat MAX98357A                        | 7 + 2 terminal speaker                            |
| **M4**  | MPU-6050 (modul GY-521)                  | 4 dari 8                                          |
| **LS1** | Speaker 4–8 Ω, 1–3 W                     | 2                                                 |
| **P1**  | PCB lubang (perfboard) ±3 × 4 cm         | papan bantu titik sambung                         |

Kabel: 26–28 AWG. Merah untuk +, hitam untuk GND, warna lain untuk sinyal.

---

## 3. Titik sambung (net)

Satu **titik sambung** = semua kaki yang harus tersambung jadi satu. Ini daftar
lengkapnya. Kalau ragu sebuah kaki ke mana, cari di sini.

| Titik | Semua kaki yang tersambung ke titik ini |
|---|---|
| **BAT_MENTAH** | BT1 +, U2 B+, SW1 kaki 1 |
| **VBAT** | SW1 kaki 2 (tengah), U1 pad BAT+, M3 VIN, C2 +, R1 kaki 1 |
| **GND** | BT1 −, U2 B−, U1 pad BAT−, U1 pin GND, R2 kaki 2, C1 kaki 2, C2 −, M1 GND, M2 GND, M2 L/R, M3 GND, M4 GND |
| **3V3** | U1 pin 3V3, M1 VCC, M1 RST, M1 BL (kalau ada), M2 VDD, M4 VCC |
| **BAT_ADC** | U1 D0, R1 kaki 2, R2 kaki 1, C1 kaki 1 |
| **I2S_BCLK** | U1 D1, M2 SCK, M3 BCLK |
| **I2S_WS** | U1 D2, M2 WS, M3 LRC |
| **MIC_DATA** | U1 D3, M2 SD |
| **AMP_DATA** | U1 D9, M3 DIN |
| **I2C_SDA** | U1 D4, M4 SDA |
| **I2C_SCL** | U1 D5, M4 SCL |
| **LCD_DC** | U1 D6, M1 DC |
| **LCD_CS** | U1 D7, M1 CS |
| **LCD_CLK** | U1 D8, M1 SCL |
| **LCD_DATA** | U1 D10, M1 SDA |
| **SPEAKER+** | M3 terminal +, LS1 + |
| **SPEAKER−** | M3 terminal −, LS1 − |

Kaki yang **tidak disambung ke mana pun**: SW1 kaki 3, U1 pin 5V, M3 GAIN,
M3 SD, M4 XDA, M4 XCL, M4 AD0, M4 INT.

---

## 4. Gambar rangkaian

```
                       ┌─────────── TITIK BAT_MENTAH ───────────┐
  BT1 + (merah) ───────┤                                        │
                       ├──── U2 B+                              │
                       └──── SW1 kaki 1                         │
                                                                 
                       SW1 kaki 2 (tengah) = TITIK VBAT
                         ├──── U1 pad BAT+  (bawah XIAO)
                         ├──── M3 VIN
                         ├──── C2 (+)
                         └──── R1 kaki 1
                                  R1 kaki 2 ─┬─ TITIK BAT_ADC ── U1 D0
                                             ├─ R2 kaki 1
                                             └─ C1 kaki 1
                                  R2 kaki 2 ─── GND
                                  C1 kaki 2 ─── GND

  BT1 − (hitam) ── TITIK GND ── U2 B−, U1 pad BAT−, U1 pin GND,
                                C2 (−), R2 kaki 2, C1 kaki 2,
                                GND semua modul, M2 L/R

  U1 pin 3V3 ── TITIK 3V3 ── M1 VCC, M1 RST, M1 BL, M2 VDD, M4 VCC
```

Arus saat saklar ON: BT1 → SW1 → VBAT → XIAO, amplifier, pembagi.
Arus saat mengisi: USB-C U2 → U2 → BT1 (saklar boleh ON atau OFF).

---

## 5. Sambungan per komponen, kaki demi kaki

### U1 — XIAO ESP32S3

Dilihat dari atas, USB-C di atas.

```
             ┌──── USB-C ────┐
   D0  GPIO1 │●             ●│ 5V
   D1  GPIO2 │●             ●│ GND
   D2  GPIO3 │●   XIAO      ●│ 3V3
   D3  GPIO4 │●  ESP32S3    ●│ D10 GPIO9
   D4  GPIO5 │●             ●│ D9  GPIO8
   D5  GPIO6 │●             ●│ D8  GPIO7
   D6 GPIO43 │●   [R]  [B]  ●│ D7  GPIO44
             └───────────────┘
   Sisi bawah, dekat USB-C: pad BAT+ dan BAT−
```

| Kaki U1 | Titik | Disambung ke |
|---|---|---|
| D0 (GPIO1) | BAT_ADC | R1 kaki 2, R2 kaki 1, C1 kaki 1 (di papan P1) |
| D1 (GPIO2) | I2S_BCLK | M2 SCK **dan** M3 BCLK |
| D2 (GPIO3) | I2S_WS | M2 WS **dan** M3 LRC |
| D3 (GPIO4) | MIC_DATA | M2 SD |
| D4 (GPIO5) | I2C_SDA | M4 SDA |
| D5 (GPIO6) | I2C_SCL | M4 SCL |
| D6 (GPIO43) | LCD_DC | M1 DC |
| D7 (GPIO44) | LCD_CS | M1 CS |
| D8 (GPIO7) | LCD_CLK | M1 SCL |
| D9 (GPIO8) | AMP_DATA | M3 DIN |
| D10 (GPIO9) | LCD_DATA | M1 SDA |
| 3V3 | 3V3 | rel 3V3 di papan P1 |
| GND | GND | rel GND di papan P1 |
| 5V | — | **tidak disambung** |
| Pad BAT+ (bawah) | VBAT | rel VBAT di papan P1 |
| Pad BAT− (bawah) | GND | rel GND di papan P1 |
| Soket U.FL | — | antena bawaan XIAO |
| Tombol B | — | tombol bicara (sudah di board) |
| Tombol R | — | reset (sudah di board) |

### U2 — IP2312

| Kaki U2 | Titik | Disambung ke |
|---|---|---|
| B+ (BAT+) | BAT_MENTAH | BT1 + **dan** SW1 kaki 1 |
| B− (BAT−) | GND | BT1 − **dan** rel GND di papan P1 |
| USB-C | — | charger 5 V, hanya untuk mengisi |
| OUT+/OUT− (kalau modulnya punya) | — | **tidak disambung** |

Pilihan tegangan penuh di modul: **4,2 V**.

### BT1 — Baterai

| Kabel BT1 | Titik | Disambung ke |
|---|---|---|
| + (merah) | BAT_MENTAH | U2 B+ |
| − (hitam) | GND | U2 B− |

Ukur dengan multimeter sebelum menyolder: + harus positif terhadap −.
Disambung **paling akhir**.

### SW1 — Saklar geser SPDT

Saklar punya 3 kaki berderet. Kaki tengah (kaki 2) selalu tersambung ke salah
satu kaki ujung, bergantian sesuai posisi tuas. Pastikan dengan multimeter
mode bunyi.

| Kaki SW1 | Titik | Disambung ke |
|---|---|---|
| Kaki 1 (ujung) | BAT_MENTAH | U2 B+ |
| Kaki 2 (tengah) | VBAT | rel VBAT di papan P1 |
| Kaki 3 (ujung lain) | — | **tidak disambung** |

Posisi tuas ke arah kaki 1 = ON. Posisi ke arah kaki 3 = OFF.

### R1 — Resistor 100 kΩ (atas pembagi)

Resistor tidak punya polaritas: kaki mana saja boleh jadi kaki 1.

| Kaki R1 | Titik | Disambung ke |
|---|---|---|
| Kaki 1 | VBAT | rel VBAT di papan P1 |
| Kaki 2 | BAT_ADC | R2 kaki 1, C1 kaki 1, kabel ke U1 D0 |

### R2 — Resistor 100 kΩ (bawah pembagi)

| Kaki R2 | Titik | Disambung ke |
|---|---|---|
| Kaki 1 | BAT_ADC | R1 kaki 2, C1 kaki 1, kabel ke U1 D0 |
| Kaki 2 | GND | rel GND di papan P1 |

### C1 — Keramik 100 nF (peredam derau ADC)

Tidak punya polaritas.

| Kaki C1 | Titik | Disambung ke |
|---|---|---|
| Kaki 1 | BAT_ADC | R1 kaki 2, R2 kaki 1, kabel ke U1 D0 |
| Kaki 2 | GND | rel GND di papan P1 |

Hasil pembagi: D0 melihat **separuh** tegangan baterai. Baterai 4,2 V → D0
2,1 V. Baterai 3,7 V → D0 1,85 V.

### C2 — Elco 100 µF (cadangan arus amplifier)

**Punya polaritas.** Kaki panjang = +. Badan bergaris putih/abu = −.

| Kaki C2 | Titik | Disambung ke |
|---|---|---|
| + (kaki panjang) | VBAT | M3 VIN |
| − (sisi bergaris) | GND | M3 GND |

Solder C2 langsung di kaki VIN dan GND modul M3, sedekat mungkin.
Elco terbalik bisa menggembung atau meletus.

### M1 — Layar GC9A01

Label `SCL`/`SDA` di layar ini adalah **SPI** (clock dan data), bukan I2C.

| Kaki M1 | Titik | Disambung ke |
|---|---|---|
| VCC | 3V3 | rel 3V3 di papan P1 |
| GND | GND | rel GND di papan P1 |
| SCL | LCD_CLK | U1 D8 |
| SDA | LCD_DATA | U1 D10 |
| DC | LCD_DC | U1 D6 |
| CS | LCD_CS | U1 D7 |
| RST | 3V3 | rel 3V3 di papan P1 |
| BL (kalau ada) | 3V3 | rel 3V3 di papan P1 |

### M2 — Mikrofon INMP441

| Kaki M2 | Titik | Disambung ke |
|---|---|---|
| VDD | 3V3 | rel 3V3 di papan P1 |
| GND | GND | rel GND di papan P1 |
| SCK | I2S_BCLK | U1 D1 **dan** M3 BCLK |
| WS | I2S_WS | U1 D2 **dan** M3 LRC |
| SD | MIC_DATA | U1 D3 |
| L/R | GND | rel GND di papan P1 (atau langsung ke GND M2) |

Lubang mic menghadap keluar casing, jauh dari speaker.

### M3 — Penguat MAX98357A

| Kaki M3 | Titik | Disambung ke |
|---|---|---|
| VIN | VBAT | rel VBAT di papan P1, dan C2 + |
| GND | GND | rel GND di papan P1, dan C2 − |
| BCLK | I2S_BCLK | M2 SCK (yang juga ke U1 D1) |
| LRC | I2S_WS | M2 WS (yang juga ke U1 D2) |
| DIN | AMP_DATA | U1 D9 |
| GAIN | — | **tidak disambung** (penguatan 9 dB) |
| SD | — | **tidak disambung** (modul sudah menarik ke mode mono) |
| Terminal + | SPEAKER+ | LS1 + |
| Terminal − | SPEAKER− | LS1 − |

Terminal speaker **jangan** disambung ke GND.

### M4 — MPU-6050 (GY-521)

| Kaki M4 | Titik | Disambung ke |
|---|---|---|
| VCC | 3V3 | rel 3V3 di papan P1 |
| GND | GND | rel GND di papan P1 |
| SCL | I2C_SCL | U1 D5 |
| SDA | I2C_SDA | U1 D4 |
| XDA | — | **tidak disambung** |
| XCL | — | **tidak disambung** |
| AD0 | — | **tidak disambung** (alamat 0x68) |
| INT | — | **tidak disambung** |

### LS1 — Speaker

| Kaki LS1 | Titik | Disambung ke |
|---|---|---|
| + (merah/bertanda +) | SPEAKER+ | M3 terminal + |
| − | SPEAKER− | M3 terminal − |

---

## 6. Papan bantu P1

Banyak kaki harus bertemu di satu titik (GND punya 12 kaki). Supaya rapi,
semua titik daya dan pembagi baterai dikumpulkan di satu potong PCB lubang.

```
  P1 (dilihat dari atas, tiap ● = satu lubang)

  Rel VBAT  ●──●──●──●──●──●      ← SW1 kaki 2, U1 BAT+, M3 VIN, R1 kaki 1
  Rel 3V3   ●──●──●──●──●──●──●   ← U1 3V3, M1 VCC, M1 RST, M1 BL, M2 VDD, M4 VCC
  Rel GND   ●──●──●──●──●──●──●──●──●──●  ← U2 B−, U1 BAT−, U1 GND, R2, C1,
                                             M1, M2 GND, M2 L/R, M3, M4

            R1 berdiri:  kaki 1 di Rel VBAT
                         kaki 2 di titik ADC ●
            R2 berdiri:  kaki 1 di titik ADC ●
                         kaki 2 di Rel GND
            C1:          kaki 1 di titik ADC ●
                         kaki 2 di Rel GND
            Titik ADC ● ── kabel ke U1 D0
```

Cara membuat rel: di sisi bawah P1, tarik satu kawat (atau sisa kaki
resistor) menyusuri satu baris lubang, solder di setiap lubang. Tiga rel
tidak boleh bersentuhan.

Sinyal (D1–D10) **tidak** lewat P1: kabelnya langsung dari XIAO ke modul.
Untuk D1 dan D2 yang menuju dua modul: kabel dari XIAO ke M2, lalu kabel
kedua dari kaki M2 yang sama ke M3. Panjang total BCLK di bawah 15 cm.

---

## 7. Daya: alasan dan angka

- **Baterai lewat pad BAT XIAO, bukan pin 5V.** Pin 5V tersambung langsung ke
  USB-C. Kalau baterai di sana dan USB-C XIAO dicolok, 5 V dari laptop masuk
  ke baterai tanpa pengaturan.
- **Amplifier dari VBAT.** Pin 5V hanya bertegangan saat USB-C dicolok. Dari
  3V3, lonjakan arus speaker (±1 A) berebut dengan WiFi di regulator XIAO
  (maks ±700 mA) dan bisa memicu reset.
- **Pembagi setelah saklar.** Saat OFF, pembagi tidak menguras baterai.
- **Saklar OFF = baterai terputus total** dari XIAO, amplifier, dan pembagi.
- **Mengisi:** USB-C di IP2312, saklar ON atau OFF. Arus 1 A → penuh ±2,5 jam.
- **Saat upload** lewat USB-C XIAO dengan saklar ON, pengisi bawaan XIAO ikut
  mengisi (±100 mA). Aman, tapi sebaiknya cabut USB-C IP2312 saat itu.
- **Daya tahan:** Momot rata-rata 100–150 mA saat WiFi aktif → 2000 mAh cukup
  ±12–18 jam.
- **Batas di firmware** (`baterai.h`): di bawah 3300 mV Momot tidur, boot
  butuh 3400 mV, bacaan di bawah 2500 mV dianggap pembagi tidak terpasang.

### Menyolder pad BAT XIAO

Pad BAT+ dan BAT− di sisi bawah XIAO, dekat USB-C, bertanda `+` dan `−`.

1. Bersihkan pad, oleskan flux.
2. Lapisi pad dengan timah tipis (*tinning*), solder ±330 °C, 1–2 detik.
3. Kupas kabel 26–28 AWG 2 mm, pilin, lapisi timah.
4. Tempelkan kabel rata di atas pad, sentuh solder 1–2 detik sampai timah
   keduanya menyatu. Jangan menekan terlalu lama: pad bisa terangkat.
5. Arahkan kabel sejajar board, tahan dengan lem panas atau selotip supaya
   tarikan kabel tidak mencabut pad.
6. Ukur: BAT+ ke BAT− **tidak berbunyi**.

> **Peringatan polaritas.** Baterai terbalik di IP2312 atau pad BAT XIAO
> langsung merusak modulnya. Ukur dulu, sambung baterai paling akhir.

---

## 8. Urutan rakit dan tes

Rakit satu tahap, tes, baru lanjut. Kalau satu tahap gagal, masalahnya pasti
di tahap itu. Tahap 1–4 memakai daya dari USB-C XIAO, belum ada baterai.

### Tahap 0 — XIAO saja

1. Pasang antena U.FL.
2. Colok USB-C ke laptop, tanpa modul apa pun.
3. Port baru muncul (`/dev/cu.usbmodem…`).
4. Upload `arduino/MomotTes`.

**Harus:** Serial Monitor 115200 menampilkan `=== MOMOT TES ===`,
`Chip ESP32-S3`, `Flash 8 MB`, `PSRAM 8192 KB`.

Kalau upload gagal: tahan **B**, tekan **R**, lepas **B**, lalu upload lagi.

### Tahap 1 — Papan P1 dan layar

1. Buat rel 3V3 dan GND di P1. Sambung U1 3V3 dan U1 GND ke rel.
2. Sambung M1 sesuai tabel M1.

**Harus:** layar merah, hijau, biru, lalu teks "MOMOT" dan penghitung yang
naik tiap detik.

### Tahap 2 — Mikrofon

Sambung M2 sesuai tabel M2.

**Harus:** angka `mic` di Serial dan layar naik tajam saat bertepuk tangan.

### Tahap 3 — Amplifier dan speaker

1. Sambung M3 sesuai tabel M3, **kecuali VIN**.
2. Sementara (belum ada baterai): VIN M3 ke rel 3V3.
3. Pasang C2 di VIN dan GND M3.
4. Sambung LS1.
5. Tekan tombol B.

**Harus:** bunyi beep. Angka mic tetap terbaca (percabangan D1/D2 benar).

### Tahap 4 — MPU-6050

Sambung M4 sesuai tabel M4.

**Harus:** `MPU-6050: ADA` di Serial, `MPU ada` di layar.

### Tahap 5 — Baterai, IP2312, saklar, pembagi

1. Cabut USB-C XIAO.
2. Buat rel VBAT di P1.
3. Pindahkan VIN M3 dari rel 3V3 ke rel VBAT.
4. Pasang R1, R2, C1 di P1. Kabel dari titik ADC ke U1 D0.
5. Solder kabel pad BAT+ U1 ke rel VBAT, pad BAT− U1 ke rel GND.
6. SW1 kaki 2 ke rel VBAT. SW1 kaki 1 ke U2 B+. U2 B− ke rel GND.
7. Cek dengan multimeter, **tanpa baterai**:
   - rel VBAT ke rel GND: **tidak berbunyi**
   - rel 3V3 ke rel GND: **tidak berbunyi**
   - U2 B+ ke U2 B−: **tidak berbunyi**
8. Sambung BT1 ke U2 B+ dan B− (paling akhir).

**Harus:**
| Keadaan | Ukur | Hasil |
|---|---|---|
| Saklar OFF | rel VBAT ke GND | 0 V, Momot mati |
| Saklar ON | rel VBAT ke GND | sama dengan baterai (3,3–4,2 V) |
| Saklar ON | rel 3V3 ke GND | 3,3 V |
| Saklar ON | U1 D0 ke GND | separuh tegangan baterai |
| Saklar ON | angka `bat` di layar | ±50 mV dari ukuran multimeter |
| Saklar OFF, USB-C IP2312 dicolok | LED IP2312 | menyala (mengisi), Momot tetap mati |

### Tahap 6 — Firmware lengkap

Upload `arduino/Momot` (pengaturan di bagian 9). Momot masuk penyiapan WiFi
lewat aplikasi (BLE).

---

## 9. Firmware

### Pengaturan Arduino IDE

| Tools | Nilai |
|---|---|
| Board | **XIAO_ESP32S3** |
| USB CDC On Boot | Enabled (bawaan) |
| PSRAM | **OPI PSRAM** |
| Flash Size | 8MB (bawaan) |
| Partition Scheme | **Default with spiffs (3MB APP/1.5MB SPIFFS)** |
| Port | `/dev/cu.usbmodem…` milik XIAO |

Library: Adafruit GFX, Adafruit GC9A01A, ArduinoJson 7.

Lewat terminal:

```bash
arduino-cli compile -b "esp32:esp32:XIAO_ESP32S3:PSRAM=opi,PartitionScheme=default_8MB" ~/Downloads/ESP_VoCat/arduino/Momot
```

```bash
arduino-cli upload -b "esp32:esp32:XIAO_ESP32S3:PSRAM=opi,PartitionScheme=default_8MB" -p /dev/cu.usbmodemXXXX ~/Downloads/ESP_VoCat/arduino/Momot
```

Ukuran: firmware lengkap 2.497.042 byte (74% dari 3 MB), sketch tes
361.167 byte. OTA tetap bisa karena skema 8 MB punya dua slot aplikasi.

### Perubahan kode

Pin dipilih otomatis lewat makro board `ARDUINO_XIAO_ESP32S3` (atau
`-DBOARD_XIAO` untuk PlatformIO). Board lama tetap terkompilasi seperti
sebelumnya.

| Berkas | Perubahan |
|---|---|
| `config.h` | Blok pin XIAO: `I2S_RX` = `I2S_TX` = `I2S_NUM_0`, `I2S_DUPLEX`, `PIN_LCD_RST -1`, `PIN_IMU_INT -1` |
| `audio.cpp` | Kalau `I2S_DUPLEX`: satu driver `MASTER\|TX\|RX`, BCLK/WS bersama, data keluar D9, data masuk D3 |
| `MomotTes.ino` | Pin XIAO, satu `I2SClass` dupleks 32-bit stereo |

### Catatan pin

- **D6/D7 (GPIO43/44)** adalah UART0. ROM ESP mengirim log boot di GPIO43
  sesaat setelah reset. Aman: tanpa clock di D8, layar tidak menerima data.
  `Serial` di XIAO memakai USB-C.
- **D2 (GPIO3)** pin strapping JTAG; hanya berpengaruh kalau eFuse JTAG
  diubah.
- **RST layar diikat ke 3V3**; driver memakai reset perangkat lunak.

---

## 10. Masalah yang mungkin muncul

| Gejala | Penyebab paling mungkin | Cek |
|---|---|---|
| Port tidak muncul | Kabel USB-C hanya untuk mengisi | Ganti kabel data |
| Upload `No serial data received` | Chip tidak masuk mode download | Tahan B, tekan R, lepas B |
| Layar hitam, Serial jalan | SCL/SDA layar tertukar, RST mengambang | M1 SCL ke D8, SDA ke D10, RST ke 3V3 |
| Layar putih | CS atau DC salah | M1 CS ke D7, DC ke D6 |
| Mic selalu 0 | L/R mengambang, SD salah pin | M2 L/R ke GND, SD ke D3 |
| Mic jalan, speaker diam | DIN salah, VIN tidak ada | M3 DIN ke D9, ukur VIN |
| Speaker mendesis keras | GND amp jauh dari GND XIAO | GND M3 ke rel GND P1 |
| `MPU-6050: TIDAK ADA` | SDA/SCL tertukar | M4 SDA ke D4, SCL ke D5 |
| `bat` 0 atau aneh | Pembagi belum disambung | Ukur D0: separuh VBAT |
| Reset saat suara keras | Baterai lemah, VIN M3 masih di 3V3 | Isi baterai, VIN ke rel VBAT, C2 terpasang |
| Tidak mengisi saat OFF | Baterai tersambung setelah saklar | BT1 harus langsung di U2 B+/B− |
| Momot tidak mati saat OFF | SW1 kaki salah | VBAT harus di kaki tengah (kaki 2) |
| WiFi sering putus | Antena U.FL belum dipasang | Pasang antena |
