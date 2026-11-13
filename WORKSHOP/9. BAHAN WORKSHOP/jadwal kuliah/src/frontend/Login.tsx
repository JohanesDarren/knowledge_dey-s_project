import React, { useState } from 'react';
import { BookOpen, LogIn } from 'lucide-react';

interface LoginProps {
  onLogin: () => void;
  onNavigateRegister: () => void;
}

export default function Login({ onLogin, onNavigateRegister }: LoginProps) {
  const [nim, setNim] = useState('');
  const [password, setPassword] = useState('');

  const handleSubmit = (e: React.FormEvent) => {
    e.preventDefault();
    if (nim && password) {
      onLogin();
    }
  };

  return (
    <div className="min-h-screen bg-[#F3F4F6] font-sans text-slate-900 flex flex-col justify-center py-12 sm:px-6 lg:px-8">
      <div className="sm:mx-auto sm:w-full sm:max-w-md">
        <div className="flex justify-center">
          <div className="h-16 w-16 bg-[#1E3A8A] rounded-2xl shadow-xl flex items-center justify-center transform -rotate-3">
            <BookOpen className="h-8 w-8 text-white" />
          </div>
        </div>
        <h2 className="mt-6 text-center text-2xl font-black text-slate-800 tracking-tight uppercase">
          Portal Mahasiswa
        </h2>
        <p className="mt-2 text-center text-xs font-bold text-gray-500 uppercase tracking-widest">
          Sistem Manajemen Jadwal Kuliah
        </p>
      </div>

      <div className="mt-8 sm:mx-auto sm:w-full sm:max-w-md">
        <div className="bg-white py-8 px-4 shadow-xl sm:rounded-2xl sm:px-10 border border-gray-100">
          <form className="space-y-6" onSubmit={handleSubmit}>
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
                  value={nim}
                  onChange={(e) => setNim(e.target.value)}
                  className="appearance-none block w-full px-3 py-2 border border-gray-200 rounded-lg shadow-sm placeholder-gray-300 focus:outline-none focus:ring-2 focus:ring-[#1E3A8A] focus:border-transparent sm:text-sm font-medium text-slate-700"
                  placeholder="Masukkan NIM Anda"
                />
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
                  value={password}
                  onChange={(e) => setPassword(e.target.value)}
                  className="appearance-none block w-full px-3 py-2 border border-gray-200 rounded-lg shadow-sm placeholder-gray-300 focus:outline-none focus:ring-2 focus:ring-[#1E3A8A] focus:border-transparent sm:text-sm font-medium text-slate-700"
                  placeholder="••••••••"
                />
              </div>
            </div>

            <div>
              <button
                type="submit"
                className="w-full flex justify-center py-2.5 px-4 border border-transparent rounded-lg shadow-md text-sm font-bold text-white bg-[#1E3A8A] hover:bg-blue-900 focus:outline-none focus:ring-2 focus:ring-offset-2 focus:ring-[#1E3A8A] transition-colors"
              >
                <LogIn className="w-4 h-4 mr-2" />
                Masuk
              </button>
            </div>
          </form>

          <div className="mt-6">
            <div className="relative">
              <div className="absolute inset-0 flex items-center">
                <div className="w-full border-t border-gray-200" />
              </div>
              <div className="relative flex justify-center text-[10px] uppercase font-bold tracking-widest">
                <span className="px-2 bg-white text-gray-400">Belum punya akun?</span>
              </div>
            </div>

            <div className="mt-6">
              <button
                onClick={onNavigateRegister}
                className="w-full flex justify-center py-2.5 px-4 border border-gray-200 rounded-lg shadow-sm text-sm font-bold text-gray-600 bg-gray-50 hover:bg-gray-100 focus:outline-none focus:ring-2 focus:ring-offset-2 focus:ring-gray-200 transition-colors"
              >
                Daftar Mahasiswa Baru
              </button>
            </div>
          </div>
        </div>
      </div>
    </div>
  );
}
