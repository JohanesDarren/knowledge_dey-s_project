export interface Jadwal {
  id: string;
  nim: string;
  mataKuliah: string;
  dosen: string;
  hari: string;
  waktuMulai: string;
  waktuSelesai: string;
  ruangan: string;
}

export interface User {
  nim: string;
  nama: string;
  jurusan: string;
}
