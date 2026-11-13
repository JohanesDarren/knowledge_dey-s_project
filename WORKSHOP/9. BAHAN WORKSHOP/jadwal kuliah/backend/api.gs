/**
 * Script Google Apps Script (GAS) untuk API Endpoint (Backend)
 * 
 * Cara penggunaan:
 * 1. Tambahkan file ini di project Apps Script yang sama dengan setupDatabase.gs.
 * 2. Klik menu "Terapkan" (Deploy) > "Deployment Baru" (New deployment).
 * 3. Pilih jenis: "Aplikasi Web" (Web app).
 * 4. Atur:
 *    - Jalankan sebagai: "Saya" (Me)
 *    - Siapa yang memiliki akses: "Siapa saja" (Anyone)
 * 5. Klik "Terapkan" (Deploy) dan berikan otorisasi jika diminta.
 * 6. Salin "URL Aplikasi Web" dan tempel di 'GAS_URL' pada src/services/apiClient.ts.
 */

const SPREADSHEET_ID = SpreadsheetApp.getActiveSpreadsheet().getId();

function doGet(e) {
  try {
    const action = e.parameter.action;
    
    if (action === 'getJadwal') {
      const data = getJadwalData();
      return createJsonResponse({ status: 'success', data: data });
    }
    
    return createJsonResponse({ status: 'error', message: 'Action not found' });
  } catch (error) {
    return createJsonResponse({ status: 'error', message: error.toString() });
  }
}

function doPost(e) {
  try {
    // Karena menggunakan text/plain untuk hindari CORS, parse isi body
    const body = JSON.parse(e.postData.contents);
    const action = body.action;
    
    if (action === 'tambahJadwal') {
      const result = addJadwalData(body.data);
      return createJsonResponse({ status: 'success', data: result });
    }
    
    if (action === 'registerUser') {
      const result = registerUser(body.data);
      return createJsonResponse({ status: 'success', data: result });
    }
    
    return createJsonResponse({ status: 'error', message: 'Action not found' });
  } catch (error) {
    return createJsonResponse({ status: 'error', message: error.toString() });
  }
}

function getJadwalData() {
  const ss = SpreadsheetApp.openById(SPREADSHEET_ID);
  const sheet = ss.getSheetByName("Jadwal");
  if (!sheet) throw new Error("Tabel 'Jadwal' belum dibuat.");
  
  const data = sheet.getDataRange().getValues();
  if (data.length <= 1) return []; // Hanya header
  
  const headers = data[0];
  const rows = data.slice(1);
  
  return rows.map(row => {
    return {
      id: row[0].toString(),
      mataKuliah: row[1],
      waktuMulai: row[2],
      waktuSelesai: row[3],
      ruangan: row[4],
      hari: row[5],
      dosen: row[6]
    };
  });
}

function addJadwalData(jadwal) {
  const ss = SpreadsheetApp.openById(SPREADSHEET_ID);
  const sheet = ss.getSheetByName("Jadwal");
  if (!sheet) throw new Error("Tabel 'Jadwal' belum dibuat.");
  
  const id = Utilities.getUuid();
  const timestamp = new Date();
  
  // Sesuai urutan header: ["ID", "Mata Kuliah", "Waktu Mulai", "Waktu Selesai", "Ruangan", "Hari", "Dosen", "Created At"]
  const rowData = [
    id,
    jadwal.mataKuliah,
    jadwal.waktuMulai,
    jadwal.waktuSelesai,
    jadwal.ruangan,
    jadwal.hari,
    jadwal.dosen,
    timestamp
  ];
  
  sheet.appendRow(rowData);
  
  return { id: id, ...jadwal };
}

function registerUser(userData) {
  const ss = SpreadsheetApp.openById(SPREADSHEET_ID);
  const sheet = ss.getSheetByName("Users");
  if (!sheet) throw new Error("Tabel 'Users' belum dibuat.");
  
  const timestamp = new Date();
  
  // Sesuai urutan header: ["NIM", "Nama Lengkap", "Jurusan", "Password", "Created At"]
  const rowData = [
    userData.nim,
    userData.nama,
    userData.jurusan,
    userData.password, // Dalam aplikasi nyata, password HARUS di-hash
    timestamp
  ];
  
  sheet.appendRow(rowData);
  return { nim: userData.nim, nama: userData.nama };
}

// Fungsi pembantu untuk membuat JSON response dan mengaktifkan CORS
function createJsonResponse(responseObject) {
  return ContentService.createTextOutput(JSON.stringify(responseObject))
    .setMimeType(ContentService.MimeType.JSON);
}
