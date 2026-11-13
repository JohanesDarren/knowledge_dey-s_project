/**
 * Script Google Apps Script (GAS) untuk setup struktur Database (Tabel)
 * 
 * Cara penggunaan:
 * 1. Buat/Buka file Google Sheets baru.
 * 2. Klik menu "Ekstensi" (Extensions) > "Apps Script".
 * 3. Hapus kode bawaan (myFunction), lalu copy dan paste semua kode ini.
 * 4. Pilih fungsi 'setupDatabase' di dropdown atas, lalu klik tombol "Jalankan" (Run).
 * 5. Berikan izin otorisasi jika diminta.
 */

function setupDatabase() {
  const ss = SpreadsheetApp.getActiveSpreadsheet();

  // 1. Setup Tabel 'Users' (Data Mahasiswa/Pengguna)
  let usersSheet = ss.getSheetByName("Users");
  if (!usersSheet) {
    usersSheet = ss.insertSheet("Users");
  }
  const userHeaders = ["NIM", "Nama Lengkap", "Jurusan", "Password", "Created At"];
  usersSheet.getRange(1, 1, 1, userHeaders.length).setValues([userHeaders]);
  usersSheet.getRange(1, 1, 1, userHeaders.length).setFontWeight("bold").setBackground("#1E3A8A").setFontColor("white");
  usersSheet.setFrozenRows(1);
  usersSheet.autoResizeColumns(1, userHeaders.length);

  // 2. Setup Tabel 'Jadwal' (Data Jadwal Kuliah)
  let jadwalSheet = ss.getSheetByName("Jadwal");
  if (!jadwalSheet) {
    jadwalSheet = ss.insertSheet("Jadwal");
  }
  const jadwalHeaders = ["ID", "NIM", "Mata Kuliah", "Waktu Mulai", "Waktu Selesai", "Ruangan", "Hari", "Dosen", "Created At"];
  jadwalSheet.getRange(1, 1, 1, jadwalHeaders.length).setValues([jadwalHeaders]);
  jadwalSheet.getRange(1, 1, 1, jadwalHeaders.length).setFontWeight("bold").setBackground("#1E3A8A").setFontColor("white");
  jadwalSheet.setFrozenRows(1);
  jadwalSheet.autoResizeColumns(1, jadwalHeaders.length);

  // Hapus "Sheet1" bawaan jika ada dan tidak terpakai
  const defaultSheet = ss.getSheetByName("Sheet1");
  if (defaultSheet && ss.getSheets().length > 1) {
    ss.deleteSheet(defaultSheet);
  }

  Logger.log("Berhasil! Struktur tabel database telah dibuat di Google Sheets Anda.");
}
