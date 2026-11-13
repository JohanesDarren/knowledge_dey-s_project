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
    const nim = e.parameter.nim;
    
    if (action === 'getJadwal') {
      const data = getJadwalData(nim);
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
    
    if (action === 'login') {
      const result = loginUser(body.data);
      return createJsonResponse({ status: 'success', data: result });
    }
    
    if (action === 'registerUser') {
      const result = registerUser(body.data);
      return createJsonResponse({ status: 'success', data: result });
    }
    
    if (action === 'tambahJadwal') {
      const result = addJadwalData(body.data);
      return createJsonResponse({ status: 'success', data: result });
    }
    
    if (action === 'updateJadwal') {
      const result = updateJadwalData(body.id, body.data);
      return createJsonResponse({ status: 'success', data: result });
    }
    
    if (action === 'deleteJadwal') {
      const result = deleteJadwalData(body.id);
      return createJsonResponse({ status: 'success', data: result });
    }
    
    return createJsonResponse({ status: 'error', message: 'Action not found' });
  } catch (error) {
    return createJsonResponse({ status: 'error', message: error.toString() });
  }
}

function loginUser(credentials) {
  const ss = SpreadsheetApp.openById(SPREADSHEET_ID);
  const sheet = ss.getSheetByName("Users");
  if (!sheet) throw new Error("Tabel 'Users' belum dibuat.");
  
  const data = sheet.getDataRange().getValues();
  if (data.length <= 1) throw new Error("Belum ada user terdaftar.");
  
  const inputNim = credentials.nim.toString().trim();
  const inputPassword = credentials.password.toString();
  const inputHash = hashPassword(inputPassword);
  
  for (let i = 1; i < data.length; i++) {
    const sheetNim = data[i][0] ? data[i][0].toString().trim() : "";
    const sheetNama = data[i][1] || "";
    const sheetJurusan = data[i][2] || "";
    const sheetPassword = data[i][3] ? data[i][3].toString() : "";
    
    // Mendukung pencocokan password hash atau plain text (untuk user lama)
    if (sheetNim === inputNim && (sheetPassword === inputHash || sheetPassword === inputPassword)) {
      return { nim: sheetNim, nama: sheetNama, jurusan: sheetJurusan };
    }
  }
  
  throw new Error("NIM atau password salah.");
}

function registerUser(userData) {
  const ss = SpreadsheetApp.openById(SPREADSHEET_ID);
  const sheet = ss.getSheetByName("Users");
  if (!sheet) throw new Error("Tabel 'Users' belum dibuat.");
  
  const data = sheet.getDataRange().getValues();
  const inputNim = userData.nim.toString().trim();
  
  // Cek apakah NIM sudah terdaftar
  for (let i = 1; i < data.length; i++) {
    if (data[i][0] && data[i][0].toString().trim() === inputNim) {
      throw new Error("NIM sudah terdaftar.");
    }
  }
  
  const timestamp = new Date();
  const hashedPassword = hashPassword(userData.password.toString());
  
  // Sesuai urutan header: ["NIM", "Nama Lengkap", "Jurusan", "Password", "Created At"]
  const rowData = [
    inputNim,
    userData.nama,
    userData.jurusan,
    hashedPassword,
    timestamp
  ];
  
  sheet.appendRow(rowData);
  return { nim: inputNim, nama: userData.nama, jurusan: userData.jurusan };
}

function getJadwalData(nim) {
  const ss = SpreadsheetApp.openById(SPREADSHEET_ID);
  const sheet = ss.getSheetByName("Jadwal");
  if (!sheet) throw new Error("Tabel 'Jadwal' belum dibuat.");
  
  const data = sheet.getDataRange().getValues();
  if (data.length <= 1) return []; // Hanya header
  
  const rows = data.slice(1);
  
  // Filter berdasarkan NIM jika parameter nim diberikan
  const filteredRows = nim 
    ? rows.filter(row => row[1] && row[1].toString().trim() === nim.toString().trim()) 
    : rows;
  
  return filteredRows.map(row => {
    return {
      id: row[0] ? row[0].toString() : "",
      nim: row[1] ? row[1].toString() : "",
      mataKuliah: row[2] || "",
      waktuMulai: row[3] || "",
      waktuSelesai: row[4] || "",
      ruangan: row[5] || "",
      hari: row[6] || "",
      dosen: row[7] || ""
    };
  });
}

function addJadwalData(jadwal) {
  const ss = SpreadsheetApp.openById(SPREADSHEET_ID);
  const sheet = ss.getSheetByName("Jadwal");
  if (!sheet) throw new Error("Tabel 'Jadwal' belum dibuat.");
  
  const id = Utilities.getUuid();
  const timestamp = new Date();
  
  // Sesuai urutan header: ["ID", "NIM", "Mata Kuliah", "Waktu Mulai", "Waktu Selesai", "Ruangan", "Hari", "Dosen", "Created At"]
  const rowData = [
    id,
    jadwal.nim,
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

function updateJadwalData(id, jadwal) {
  const ss = SpreadsheetApp.openById(SPREADSHEET_ID);
  const sheet = ss.getSheetByName("Jadwal");
  if (!sheet) throw new Error("Tabel 'Jadwal' belum dibuat.");
  
  const data = sheet.getDataRange().getValues();
  if (data.length <= 1) throw new Error("Data jadwal kosong.");
  
  let targetRowIndex = -1;
  for (let i = 1; i < data.length; i++) {
    if (data[i][0] && data[i][0].toString() === id.toString()) {
      targetRowIndex = i + 1; // 1-based index
      break;
    }
  }
  
  if (targetRowIndex === -1) {
    throw new Error("Jadwal dengan ID tersebut tidak ditemukan.");
  }
  
  // Update cell ranges. Urutan header: ["ID", "NIM", "Mata Kuliah", "Waktu Mulai", "Waktu Selesai", "Ruangan", "Hari", "Dosen", "Created At"]
  // Update dari kolom NIM (kolom 2) sampai Dosen (kolom 8)
  sheet.getRange(targetRowIndex, 2, 1, 7).setValues([[
    jadwal.nim,
    jadwal.mataKuliah,
    jadwal.waktuMulai,
    jadwal.waktuSelesai,
    jadwal.ruangan,
    jadwal.hari,
    jadwal.dosen
  ]]);
  
  return { id: id, ...jadwal };
}

function deleteJadwalData(id) {
  const ss = SpreadsheetApp.openById(SPREADSHEET_ID);
  const sheet = ss.getSheetByName("Jadwal");
  if (!sheet) throw new Error("Tabel 'Jadwal' belum dibuat.");
  
  const data = sheet.getDataRange().getValues();
  if (data.length <= 1) throw new Error("Data jadwal kosong.");
  
  let targetRowIndex = -1;
  for (let i = 1; i < data.length; i++) {
    if (data[i][0] && data[i][0].toString() === id.toString()) {
      targetRowIndex = i + 1; // 1-based index
      break;
    }
  }
  
  if (targetRowIndex === -1) {
    throw new Error("Jadwal dengan ID tersebut tidak ditemukan.");
  }
  
  sheet.deleteRow(targetRowIndex);
  return { id: id };
}

// Fungsi pembantu untuk membuat JSON response dan mengaktifkan CORS
function createJsonResponse(responseObject) {
  return ContentService.createTextOutput(JSON.stringify(responseObject))
    .setMimeType(ContentService.MimeType.JSON);
}

// Fungsi helper untuk melakukan hashing SHA-256 pada password
function hashPassword(password) {
  if (!password) return "";
  const digest = Utilities.computeDigest(Utilities.DigestAlgorithm.SHA_256, password, Utilities.Charset.UTF_8);
  let hash = "";
  for (let i = 0; i < digest.length; i++) {
    let byteVal = digest[i];
    if (byteVal < 0) byteVal += 256;
    let byteString = byteVal.toString(16);
    if (byteString.length == 1) byteString = "0" + byteString;
    hash += byteString;
  }
  return hash;
}
