import React, { useState } from 'react';
import { UserPlus, ArrowLeft } from 'lucide-react';
import { registerUser } from '../services/apiClient';

interface RegisterProps {
  onRegister: () => void;
  onNavigateLogin: () => void;
}

export default function Register({ onRegister, onNavigateLogin }: RegisterProps) {
  const [formData, setFormData] = useState({
    nama: '',
    nim: '',
    jurusan: '',
    password: '',
    confirmPassword: ''
  });
  const [loading, setLoading] = useState(false);
  const [error, setError] = useState<string | null>(null);
  const [success, setSuccess] = useState<string | null>(null);

  const handleChange = (e: React.ChangeEvent<HTMLInputElement | HTMLSelectElement>) => {
    setFormData({ ...formData, [e.target.name]: e.target.value });
  };

  const handleSubmit = async (e: React.FormEvent) => {
    e.preventDefault();
    setError(null);
    setSuccess(null);

    if (formData.password !== formData.confirmPassword) {
      setError('Password dan Konfirmasi Password tidak cocok!');
      return;
    }

    setLoading(true);
    try {
      await registerUser({
        nim: formData.nim,
        nama: formData.nama,
        jurusan: formData.jurusan,
        password: formData.password
      });
      setSuccess('Registrasi berhasil! Silakan masuk dengan akun Anda.');
      setTimeout(() => {
        onRegister();
      }, 2000);
    } catch (err: any) {
      console.error(err);
      setError(err.message || 'Pendaftaran gagal. NIM mungkin sudah digunakan.');
    } finally {
      setLoading(false);
    }
  };

  return (
    <div className="min-h-screen bg-[#F3F4F6] font-sans text-slate-900 flex flex-col justify-center py-12 sm:px-6 lg:px-8">
      <div className="sm:mx-auto sm:w-full sm:max-w-md">
        <h2 className="mt-6 text-center text-2xl font-black text-slate-800 tracking-tight uppercase">
          Pendaftaran Mahasiswa
        </h2>
        <p className="mt-2 text-center text-xs font-bold text-gray-500 uppercase tracking-widest">
          Buat akun untuk mengakses jadwal Anda
        </p>
      </div>

      <div className="mt-8 sm:mx-auto sm:w-full sm:max-w-md">
        <div className="bg-white py-8 px-4 shadow-xl sm:rounded-2xl sm:px-10 border border-gray-100">
          {error && (
            <div className="mb-4 p-3 bg-red-50 border border-red-200 text-red-600 rounded-lg text-xs font-semibold flex items-center gap-2">
              <span className="w-1.5 h-1.5 rounded-full bg-red-600 animate-ping"></span>
              {error}
            </div>
          )}

          {success && (
            <div className="mb-4 p-3 bg-green-50 border border-green-200 text-green-600 rounded-lg text-xs font-semibold flex items-center gap-2">
              <span className="w-1.5 h-1.5 rounded-full bg-green-600 animate-pulse"></span>
              {success}
            </div>
          )}

          <form className="space-y-4" onSubmit={handleSubmit}>
            <div>
              <label htmlFor="nama" className="block text-[10px] font-bold text-gray-400 uppercase tracking-widest">
                Nama Lengkap
              </label>
              <div className="mt-1">
                <input
                  id="nama"
                  name="nama"
                  type="text"
                  required
                  disabled={loading || !!success}
                  value={formData.nama}
                  onChange={handleChange}
                  className="appearance-none block w-full px-3 py-2 border border-gray-200 rounded-lg shadow-sm placeholder-gray-300 focus:outline-none focus:ring-2 focus:ring-[#1E3A8A] focus:border-transparent sm:text-sm font-medium text-slate-700 disabled:opacity-50"
                  placeholder="Masukkan nama lengkap"
                />
              </div>
            </div>

            <div>
              <label htmlFor="nim" className="block text-[10px] font-bold text-gray-400 uppercase tracking-widest">
                NIM
              </label>
              <div className="mt-1">
                <input
                  id="nim"
                  name="nim"
                  type="text"
                  required
                  disabled={loading || !!success}
                  value={formData.nim}
                  onChange={handleChange}
                  className="appearance-none block w-full px-3 py-2 border border-gray-200 rounded-lg shadow-sm placeholder-gray-300 focus:outline-none focus:ring-2 focus:ring-[#1E3A8A] focus:border-transparent sm:text-sm font-medium text-slate-700 disabled:opacity-50"
                  placeholder="Masukkan NIM Anda"
                />
              </div>
            </div>

            <div>
              <label htmlFor="jurusan" className="block text-[10px] font-bold text-gray-400 uppercase tracking-widest">
                Jurusan
              </label>
              <div className="mt-1">
                <select
                  id="jurusan"
                  name="jurusan"
                  required
                  disabled={loading || !!success}
                  value={formData.jurusan}
                  onChange={handleChange}
                  className="appearance-none block w-full px-3 py-2 border border-gray-200 rounded-lg shadow-sm placeholder-gray-300 focus:outline-none focus:ring-2 focus:ring-[#1E3A8A] focus:border-transparent sm:text-sm font-medium text-slate-700 bg-white disabled:opacity-50"
                >
                  <option value="">Pilih Jurusan</option>
                  <option value="Teknik Informatika">Teknik Informatika</option>
                  <option value="Sistem Informasi">Sistem Informasi</option>
                  <option value="Teknik Komputer">Teknik Komputer</option>
                </select>
              </div>
            </div>

            <div>
              <label htmlFor="password" className="block text-[10px] font-bold text-gray-400 uppercase tracking-widest">
                Password
              </label>
              <div className="mt-1">
                <input
                  id="password"
                  name="password"
                  type="password"
                  required
                  disabled={loading || !!success}
                  value={formData.password}
                  onChange={handleChange}
                  className="appearance-none block w-full px-3 py-2 border border-gray-200 rounded-lg shadow-sm placeholder-gray-300 focus:outline-none focus:ring-2 focus:ring-[#1E3A8A] focus:border-transparent sm:text-sm font-medium text-slate-700 disabled:opacity-50"
                  placeholder="••••••••"
                />
              </div>
            </div>

            <div>
              <label htmlFor="confirmPassword" className="block text-[10px] font-bold text-gray-400 uppercase tracking-widest">
                Konfirmasi Password
              </label>
              <div className="mt-1">
                <input
                  id="confirmPassword"
                  name="confirmPassword"
                  type="password"
                  required
                  disabled={loading || !!success}
                  value={formData.confirmPassword}
                  onChange={handleChange}
                  className="appearance-none block w-full px-3 py-2 border border-gray-200 rounded-lg shadow-sm placeholder-gray-300 focus:outline-none focus:ring-2 focus:ring-[#1E3A8A] focus:border-transparent sm:text-sm font-medium text-slate-700 disabled:opacity-50"
                  placeholder="Ulangi password"
                />
              </div>
            </div>

            <div className="pt-2">
              <button
                type="submit"
                disabled={loading || !!success}
                className="w-full flex justify-center items-center py-2.5 px-4 border border-transparent rounded-lg shadow-md text-sm font-bold text-white bg-[#1E3A8A] hover:bg-blue-900 focus:outline-none focus:ring-2 focus:ring-offset-2 focus:ring-[#1E3A8A] transition-colors disabled:opacity-50"
              >
                {loading ? (
                  <>
                    <div className="w-4 h-4 rounded-full border-2 border-white/30 border-t-white animate-spin mr-2" />
                    Mendaftarkan...
                  </>
                ) : (
                  <>
                    <UserPlus className="w-4 h-4 mr-2" />
                    Daftar Sekarang
                  </>
                )}
              </button>
            </div>
          </form>

          <div className="mt-6">
            <button
              onClick={onNavigateLogin}
              disabled={loading || !!success}
              className="w-full flex justify-center items-center py-2.5 px-4 border border-gray-200 rounded-lg shadow-sm text-sm font-bold text-gray-600 bg-gray-50 hover:bg-gray-100 focus:outline-none focus:ring-2 focus:ring-offset-2 focus:ring-gray-200 transition-colors disabled:opacity-50"
            >
              <ArrowLeft className="w-4 h-4 mr-2" />
              Kembali ke Halaman Login
            </button>
          </div>
        </div>
      </div>
    </div>
  );
}
