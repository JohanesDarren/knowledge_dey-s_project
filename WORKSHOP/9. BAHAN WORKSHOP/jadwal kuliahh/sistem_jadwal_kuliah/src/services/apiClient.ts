import { Jadwal, User } from '../types';

// Web App URL dari Google Apps Script Anda (Berakhir dengan /exec)
const GAS_URL = 'https://script.google.com/macros/s/AKfycbxpAM08pT7so6pvduyrvGGfQW0u9iRdXQbXlhrm1CsLFfTvSfHsiVuDe3tauQEC9T_cnw/exec';

// Pembantu untuk request POST tanpa memicu preflight CORS OPTIONS
const postToGas = async (action: string, payload: any) => {
  const response = await fetch(GAS_URL, {
    method: 'POST',
    headers: {
      'Content-Type': 'text/plain;charset=utf-8',
    },
    body: JSON.stringify({
      action: action,
      ...payload
    }),
  });

  if (!response.ok) {
    throw new Error(`HTTP error! status: ${response.status}`);
  }

  const result = await response.json();
  if (result.status === 'success') {
    return result.data;
  } else {
    throw new Error(result.message || 'Terjadi kesalahan pada server');
  }
};

export const loginUser = async (nim: string, password: string): Promise<User> => {
  return postToGas('login', {
    data: { nim, password }
  });
};

export const registerUser = async (userData: Omit<User, 'id'> & { password: string }): Promise<User> => {
  return postToGas('registerUser', {
    data: userData
  });
};

export const fetchJadwal = async (nim?: string): Promise<Jadwal[]> => {
  try {
    const url = nim ? `${GAS_URL}?action=getJadwal&nim=${encodeURIComponent(nim)}` : `${GAS_URL}?action=getJadwal`;
    const response = await fetch(url, {
      method: 'GET',
    });
    if (!response.ok) throw new Error('Gagal mengambil data jadwal dari server');
    
    const result = await response.json();
    if (result.status === 'success') {
      return result.data as Jadwal[];
    } else {
      throw new Error(result.message || 'Gagal mengambil jadwal');
    }
  } catch (error) {
    console.error('Error fetchJadwal:', error);
    throw error;
  }
};

export const postJadwal = async (jadwal: Omit<Jadwal, 'id'>): Promise<Jadwal> => {
  return postToGas('tambahJadwal', {
    data: jadwal
  });
};

export const updateJadwal = async (id: string, jadwal: Omit<Jadwal, 'id'>): Promise<Jadwal> => {
  return postToGas('updateJadwal', {
    id: id,
    data: jadwal
  });
};

export const deleteJadwal = async (id: string): Promise<{ id: string }> => {
  return postToGas('deleteJadwal', {
    id: id
  });
};
