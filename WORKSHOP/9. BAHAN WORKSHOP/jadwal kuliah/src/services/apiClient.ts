import { Jadwal } from '../types';

// PLACEHOLDER: Ganti URL di bawah ini dengan URL Web App dari Google Apps Script Anda (Berakhir dengan /exec)
// Contoh: 'https://script.google.com/macros/s/AKfycb.../exec'
const GAS_URL = 'https://script.google.com/macros/s/AKfycbw9e3jw434lC1paUF0HzAAahHG7mkmA0H6HgJOWDiiPFt08SA4ngVYRWuqz7pqQX7cfQA/exec';

export const fetchJadwal = async (): Promise<Jadwal[]> => {
  // Jika URL belum diubah, gunakan dummy data agar UI tetap bisa di-render
  if (GAS_URL === 'https://script.google.com/macros/s/AKfycbw9e3jw434lC1paUF0HzAAahHG7mkmA0H6HgJOWDiiPFt08SA4ngVYRWuqz7pqQX7cfQA/exec') {
    await new Promise(resolve => setTimeout(resolve, 500));
    return [
      {
        id: '1',
        mataKuliah: 'Pemrograman Web',
        dosen: 'Budi Santoso, M.Kom',
        hari: 'Senin',
        waktuMulai: '08:00',
        waktuSelesai: '10:30',
        ruangan: 'Lab Komputer A'
      },
      {
        id: '2',
        mataKuliah: 'Struktur Data',
        dosen: 'Siti Aminah, Ph.D',
        hari: 'Selasa',
        waktuMulai: '10:00',
        waktuSelesai: '12:30',
        ruangan: 'Ruang 301'
      },
      {
        id: '3',
        mataKuliah: 'Basis Data',
        dosen: 'Rudi Hermawan, M.T',
        hari: 'Rabu',
        waktuMulai: '13:00',
        waktuSelesai: '15:30',
        ruangan: 'Lab Komputer B'
      },
      {
        id: '4',
        mataKuliah: 'Kalkulus',
        dosen: 'Dr. Ahmad Fauzi',
        hari: 'Senin',
        waktuMulai: '11:00',
        waktuSelesai: '13:30',
        ruangan: 'Ruang 102'
      },
      {
        id: '5',
        mataKuliah: 'Kecerdasan Buatan',
        dosen: 'Prof. Dr. Irwan',
        hari: 'Kamis',
        waktuMulai: '08:00',
        waktuSelesai: '10:30',
        ruangan: 'Ruang 405'
      }
    ];
  }

  try {
    const response = await fetch(`${GAS_URL}?action=getJadwal`, {
      method: 'GET',
    });
    if (!response.ok) throw new Error('Gagal mengambil data jadwal dari server');
    
    const result = await response.json();
    return result.data as Jadwal[];
  } catch (error) {
    console.error('Error fetchJadwal:', error);
    return [];
  }
};

export const postJadwal = async (jadwal: Omit<Jadwal, 'id'>): Promise<Jadwal> => {
  if (GAS_URL === 'https://script.google.com/macros/s/AKfycbw9e3jw434lC1paUF0HzAAahHG7mkmA0H6HgJOWDiiPFt08SA4ngVYRWuqz7pqQX7cfQA/exec') {
    await new Promise(resolve => setTimeout(resolve, 500));
    return {
      id: Math.random().toString(36).substring(7),
      ...jadwal
    };
  }

  try {
    const response = await fetch(GAS_URL, {
      method: 'POST',
      // Menggunakan text/plain agar terhindar dari isu CORS preflight di GAS
      headers: {
        'Content-Type': 'text/plain;charset=utf-8',
      },
      body: JSON.stringify({
        action: 'tambahJadwal',
        data: jadwal
      }),
    });
    
    if (!response.ok) throw new Error('Gagal menyimpan jadwal baru');
    const result = await response.json();
    
    if (result.status === 'success') {
       return result.data as Jadwal;
    } else {
       throw new Error(result.message || 'Error dari server');
    }
  } catch (error) {
    console.error('Error postJadwal:', error);
    throw error;
  }
};
