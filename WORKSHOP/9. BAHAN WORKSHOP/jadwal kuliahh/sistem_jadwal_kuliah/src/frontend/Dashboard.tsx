import React, { useEffect, useState } from 'react';
import { LogOut, Calendar, Clock, MapPin, User as UserIcon, BookOpen, LayoutDashboard, FileText, MonitorPlay, Plus, X, Edit, Trash2 } from 'lucide-react';
import { Jadwal, User } from '../types';
import { fetchJadwal, postJadwal, updateJadwal, deleteJadwal } from '../services/apiClient';

interface DashboardProps {
  currentUser: User;
  onLogout: () => void;
}

export default function Dashboard({ currentUser, onLogout }: DashboardProps) {
  const [jadwal, setJadwal] = useState<Jadwal[]>([]);
  const [loading, setLoading] = useState(true);
  const [error, setError] = useState<string | null>(null);
  
  // Modal states
  const [showAddModal, setShowAddModal] = useState(false);
  const [showEditModal, setShowEditModal] = useState(false);
  const [isSubmitting, setIsSubmitting] = useState(false);
  
  // Form states
  const [newJadwal, setNewJadwal] = useState({
    mataKuliah: '',
    waktuMulai: '',
    waktuSelesai: '',
    ruangan: '',
    dosen: '',
    hari: 'Senin'
  });
  
  const [editingJadwal, setEditingJadwal] = useState<Jadwal | null>(null);

  // Simulasi hari ini adalah Senin
  const hariIni = 'Senin';
  
  useEffect(() => {
    const loadData = async () => {
      try {
        setError(null);
        const data = await fetchJadwal(currentUser.nim);
        setJadwal(data);
      } catch (error: any) {
        console.error("Gagal memuat jadwal", error);
        setError("Gagal mengambil data jadwal dari database Google Sheets.");
      } finally {
        setLoading(false);
      }
    };
    loadData();
  }, [currentUser.nim]);

  const handleAddSubmit = async (e: React.FormEvent) => {
    e.preventDefault();
    setIsSubmitting(true);
    try {
      const addedJadwal = await postJadwal({
        ...newJadwal,
        nim: currentUser.nim
      });
      setJadwal([...jadwal, addedJadwal]);
      setShowAddModal(false);
      setNewJadwal({
        mataKuliah: '',
        waktuMulai: '',
        waktuSelesai: '',
        ruangan: '',
        dosen: '',
        hari: 'Senin'
      });
    } catch (error) {
      console.error("Gagal menambah jadwal", error);
      alert("Gagal menambah jadwal. Pastikan koneksi atau Apps Script Anda berjalan.");
    } finally {
      setIsSubmitting(false);
    }
  };

  const handleEditClick = (item: Jadwal) => {
    setEditingJadwal(item);
    setShowEditModal(true);
  };

  const handleEditSubmit = async (e: React.FormEvent) => {
    e.preventDefault();
    if (!editingJadwal) return;
    setIsSubmitting(true);
    try {
      const updated = await updateJadwal(editingJadwal.id, {
        nim: currentUser.nim,
        mataKuliah: editingJadwal.mataKuliah,
        waktuMulai: editingJadwal.waktuMulai,
        waktuSelesai: editingJadwal.waktuSelesai,
        ruangan: editingJadwal.ruangan,
        hari: editingJadwal.hari,
        dosen: editingJadwal.dosen
      });
      
      setJadwal(jadwal.map(j => j.id === editingJadwal.id ? updated : j));
      setShowEditModal(false);
      setEditingJadwal(null);
    } catch (error) {
      console.error("Gagal memperbarui jadwal", error);
      alert("Gagal memperbarui jadwal. Pastikan koneksi atau Apps Script Anda berjalan.");
    } finally {
      setIsSubmitting(false);
    }
  };

  const handleDeleteClick = async (id: string, mataKuliah: string) => {
    if (window.confirm(`Apakah Anda yakin ingin menghapus jadwal "${mataKuliah}"?`)) {
      try {
        await deleteJadwal(id);
        setJadwal(jadwal.filter(j => j.id !== id));
      } catch (error) {
        console.error("Gagal menghapus jadwal", error);
        alert("Gagal menghapus jadwal. Pastikan koneksi atau Apps Script Anda berjalan.");
      }
    }
  };

  const handleInputChange = (e: React.ChangeEvent<HTMLInputElement | HTMLSelectElement>) => {
    setNewJadwal({ ...newJadwal, [e.target.name]: e.target.value });
  };

  const handleEditInputChange = (e: React.ChangeEvent<HTMLInputElement | HTMLSelectElement>) => {
    if (editingJadwal) {
      setEditingJadwal({ ...editingJadwal, [e.target.name]: e.target.value });
    }
  };

  const jadwalHariIni = jadwal.filter(j => j.hari === hariIni).sort((a, b) => a.waktuMulai.localeCompare(b.waktuMulai));

  const urutanHari = ['Senin', 'Selasa', 'Rabu', 'Kamis', 'Jumat'];

  return (
    <div className="flex h-screen w-full bg-[#F3F4F6] font-sans text-slate-900 overflow-hidden select-none">
      {/* Sidebar */}
      <aside className="w-64 bg-[#1E3A8A] flex-col shadow-2xl z-20 shrink-0 hidden md:flex">
        <div className="p-6 border-b border-blue-800/50 mb-4">
          <h1 className="text-xl font-black text-white italic tracking-tighter">SI JADWAL <span className="font-thin opacity-50">UNIV</span></h1>
          <p className="text-[10px] text-blue-300 font-mono mt-1 uppercase tracking-widest">Portal Mahasiswa v1.2</p>
        </div>
        <nav className="flex-1 px-3 space-y-1 text-sm font-medium">
          <div className="bg-white/10 text-white p-3 rounded-lg flex items-center gap-3">
            <LayoutDashboard className="w-5 h-5 opacity-70" /> Dashboard
          </div>
          <div className="hover:bg-white/5 text-blue-100/70 p-3 rounded-lg flex items-center gap-3 transition-all cursor-pointer">
            <Calendar className="w-5 h-5 opacity-40" /> Jadwal Kuliah
          </div>
          <div className="hover:bg-white/5 text-blue-100/70 p-3 rounded-lg flex items-center gap-3 transition-all cursor-pointer">
            <FileText className="w-5 h-5 opacity-40" /> KRS Online
          </div>
          <div className="hover:bg-white/5 text-blue-100/70 p-3 rounded-lg flex items-center gap-3 transition-all cursor-pointer">
            <MonitorPlay className="w-5 h-5 opacity-40" /> E-Learning
          </div>
        </nav>
        <div className="mt-auto p-4 border-t border-blue-800/50 bg-[#162a63]">
          <div className="flex items-center gap-3 justify-between">
            <div className="flex items-center gap-3 min-w-0">
              <div className="w-10 h-10 rounded-full bg-blue-500 border-2 border-white/20 flex items-center justify-center font-bold text-white text-xs shrink-0">
                {currentUser.nama.substring(0, 2).toUpperCase()}
              </div>
              <div className="min-w-0">
                <p className="text-xs font-bold text-white truncate">{currentUser.nama}</p>
                <p className="text-[10px] text-blue-300 truncate">{currentUser.nim}</p>
              </div>
            </div>
            <button onClick={onLogout} className="text-blue-300 hover:text-white transition-colors shrink-0" title="Keluar">
              <LogOut className="w-5 h-5" />
            </button>
          </div>
        </div>
      </aside>

      {/* Main Content */}
      <main className="flex-1 flex flex-col h-full overflow-hidden">
        <header className="h-14 bg-white border-b border-gray-200 px-4 md:px-8 flex items-center justify-between shrink-0 shadow-sm">
          <div className="flex items-center gap-2">
            <span className="text-xs text-gray-400 font-semibold uppercase tracking-widest hidden sm:inline">Portal</span>
            <span className="text-gray-300 hidden sm:inline">/</span>
            <h2 className="text-sm font-bold text-gray-800 truncate">Prodi: {currentUser.jurusan}</h2>
          </div>
          <div className="flex items-center gap-4 md:gap-6">
            <div className="text-right hidden sm:block">
              <p className="text-[10px] text-gray-400 font-bold uppercase">Sesi Aktif</p>
              <p className="text-sm font-black text-[#1E3A8A]">{currentUser.nama}</p>
            </div>
            <button onClick={onLogout} className="md:hidden bg-gray-100 text-gray-600 text-[11px] px-3 py-2 rounded font-bold hover:bg-gray-200 transition-colors">
              Keluar
            </button>
          </div>
        </header>

        <div className="flex-1 p-4 md:p-6 space-y-6 overflow-hidden flex flex-col">
          {error && (
            <div className="p-3 bg-amber-50 border border-amber-200 text-amber-800 rounded-lg text-xs font-semibold shrink-0">
              {error}
            </div>
          )}

          {loading ? (
            <div className="flex justify-center items-center h-full">
              <div className="animate-spin rounded-full h-8 w-8 border-b-2 border-[#1E3A8A]"></div>
            </div>
          ) : (
            <>
              {/* Top Summary Cards */}
              <div className="grid grid-cols-1 sm:grid-cols-2 lg:grid-cols-4 gap-4 shrink-0 overflow-y-auto md:overflow-visible pb-2 md:pb-0">
                {jadwalHariIni.length > 0 ? jadwalHariIni.slice(0, 3).map((item, i) => (
                  <div key={item.id} className="bg-white p-4 rounded-xl shadow-sm border border-gray-100 flex items-center gap-4 hover:shadow-md hover:-translate-y-1 transition-all duration-300 cursor-default">
                     <div className={`w-10 h-10 rounded-lg flex items-center justify-center shrink-0 ${i%3 === 0 ? 'bg-blue-50 text-[#1E3A8A]' : i%3 === 1 ? 'bg-green-50 text-green-600' : 'bg-orange-50 text-orange-600'}`}>
                        <Clock className="w-5 h-5" />
                     </div>
                     <div className="min-w-0">
                        <p className="text-[10px] font-bold text-gray-400 uppercase tracking-tighter truncate">{item.waktuMulai} - {item.waktuSelesai} • {item.ruangan}</p>
                        <p className="text-sm font-black text-slate-800 truncate">{item.mataKuliah}</p>
                     </div>
                  </div>
                )) : (
                  <div className="col-span-full md:col-span-1 bg-white p-4 rounded-xl shadow-sm border border-gray-100 flex items-center gap-4 hover:shadow-md hover:-translate-y-1 transition-all duration-300">
                    <div className="w-10 h-10 bg-gray-50 text-gray-400 rounded-lg flex items-center justify-center">
                      <Calendar className="w-5 h-5" />
                    </div>
                    <div>
                      <p className="text-[10px] font-bold text-gray-400 uppercase tracking-tighter">Hari Ini</p>
                      <p className="text-sm font-black text-slate-800">Tidak ada jadwal</p>
                    </div>
                  </div>
                )}
                
                {jadwalHariIni.length < 4 && (
                   <div className="bg-white p-4 rounded-xl shadow-sm border border-gray-100 flex items-center gap-4 hover:shadow-md hover:-translate-y-1 transition-all duration-300">
                      <div className="w-10 h-10 bg-purple-50 text-purple-600 rounded-lg flex items-center justify-center">
                         <UserIcon className="w-5 h-5" />
                      </div>
                      <div>
                         <p className="text-[10px] font-bold text-gray-400 uppercase tracking-tighter">Total Kelas Anda</p>
                         <p className="text-sm font-black text-slate-800">{jadwal.length} Mata Kuliah</p>
                      </div>
                   </div>
                )}
              </div>

              {/* Weekly Schedule Cards */}
              <div className="flex-1 bg-white rounded-2xl shadow-sm border border-gray-200 overflow-hidden flex flex-col">
                <div className="px-6 py-4 border-b border-gray-100 bg-gray-50/50 flex justify-between items-center shrink-0">
                  <h3 className="text-sm font-black text-slate-700 uppercase tracking-wider">Jadwal Kuliah Mingguan</h3>
                  <button onClick={() => setShowAddModal(true)} className="bg-[#1E3A8A] text-white text-xs px-3 py-1.5 rounded font-bold shadow-sm hover:bg-blue-900 transition-colors flex items-center gap-1">
                    <Plus className="w-4 h-4" />
                    Tambah Jadwal
                  </button>
                </div>
                <div className="flex-1 overflow-auto p-4 md:p-6 bg-gray-50/30">
                  {jadwal.length === 0 ? (
                     <div className="text-center py-12 text-gray-400 font-medium">Belum ada data jadwal kuliah. Klik "Tambah Jadwal" untuk memulai!</div>
                  ) : (
                    <div className="space-y-6">
                      {urutanHari.map(hari => {
                         const jadwalHariItu = jadwal.filter(j => j.hari === hari).sort((a, b) => a.waktuMulai.localeCompare(b.waktuMulai));
                         if (jadwalHariItu.length === 0) return null;
                         
                         return (
                           <div key={hari} className="space-y-3">
                             <div className="flex items-center gap-3 sticky top-0 bg-gray-50/90 backdrop-blur py-2 z-10 -mx-2 px-2">
                               <div className="w-8 h-8 rounded-full bg-[#1E3A8A] text-white flex items-center justify-center font-bold text-xs shadow-sm">
                                  {hari.substring(0, 3)}
                               </div>
                               <h4 className="font-bold text-slate-700 uppercase tracking-wider text-sm">{hari}</h4>
                               <div className="flex-1 h-px bg-gray-200 ml-2"></div>
                             </div>
                             <div className="grid grid-cols-1 md:grid-cols-2 lg:grid-cols-3 gap-4">
                               {jadwalHariItu.map((item, index) => {
                                 const colorStyles = [
                                   'bg-white border-blue-500 text-[#1E3A8A] ring-1 ring-blue-100',
                                   'bg-white border-orange-500 text-orange-950 ring-1 ring-orange-100',
                                   'bg-white border-purple-500 text-purple-950 ring-1 ring-purple-100',
                                   'bg-white border-green-500 text-green-950 ring-1 ring-green-100',
                                 ];
                                 const tagStyles = [
                                   'bg-blue-50 text-blue-700',
                                   'bg-orange-50 text-orange-700',
                                   'bg-purple-50 text-purple-700',
                                   'bg-green-50 text-green-700',
                                 ]
                                 const styleIdx = (hari.length + index) % colorStyles.length;
                                 const selectedStyle = colorStyles[styleIdx];
                                 const selectedTagStyle = tagStyles[styleIdx];

                                 return (
                                   <div key={item.id} className={`p-4 rounded-xl border-l-4 shadow-sm hover:shadow-lg hover:-translate-y-1 transition-all duration-300 cursor-default flex flex-col justify-between ${selectedStyle}`}>
                                     <div>
                                       <div className="flex justify-between items-start mb-2">
                                         <h5 className="font-black text-sm pr-2 leading-tight">{item.mataKuliah}</h5>
                                         <span className={`shrink-0 px-2 py-1 rounded text-[10px] font-mono font-bold whitespace-nowrap ${selectedTagStyle}`}>
                                           {item.waktuMulai}
                                         </span>
                                       </div>
                                       <div className="space-y-1.5 text-xs opacity-70 mt-3 font-medium">
                                         <div className="flex items-center gap-2">
                                           <Clock className="w-3.5 h-3.5" /> {item.waktuMulai} - {item.waktuSelesai} WIB
                                         </div>
                                         <div className="flex items-center gap-2">
                                           <MapPin className="w-3.5 h-3.5" /> {item.ruangan}
                                         </div>
                                         <div className="flex items-center gap-2">
                                           <UserIcon className="w-3.5 h-3.5" /> {item.dosen}
                                         </div>
                                       </div>
                                     </div>
                                     <div className="mt-4 pt-2 border-t border-slate-100 flex justify-end gap-2 shrink-0">
                                       <button 
                                         onClick={(e) => { e.stopPropagation(); handleEditClick(item); }}
                                         className="p-1.5 text-slate-400 hover:text-[#1E3A8A] hover:bg-slate-100 rounded transition-colors"
                                         title="Ubah Jadwal"
                                       >
                                         <Edit className="w-3.5 h-3.5" />
                                       </button>
                                       <button 
                                         onClick={(e) => { e.stopPropagation(); handleDeleteClick(item.id, item.mataKuliah); }}
                                         className="p-1.5 text-slate-400 hover:text-red-600 hover:bg-slate-100 rounded transition-colors"
                                         title="Hapus Jadwal"
                                       >
                                         <Trash2 className="w-3.5 h-3.5" />
                                       </button>
                                     </div>
                                   </div>
                                 );
                               })}
                             </div>
                           </div>
                         );
                      })}
                    </div>
                  )}
                </div>
              </div>
            </>
          )}
        </div>
      </main>

      {/* Add Modal */}
      {showAddModal && (
        <div className="fixed inset-0 z-50 flex items-center justify-center p-4 bg-black/50 backdrop-blur-sm">
          <div className="bg-white rounded-2xl shadow-2xl w-full max-w-md overflow-hidden flex flex-col max-h-full">
            <div className="px-6 py-4 border-b border-gray-100 bg-gray-50 flex justify-between items-center shrink-0">
              <h3 className="font-black text-slate-700 uppercase tracking-wider">Tambah Jadwal Baru</h3>
              <button onClick={() => setShowAddModal(false)} className="text-gray-400 hover:text-gray-600 transition-colors">
                <X className="w-5 h-5" />
              </button>
            </div>
            <div className="p-6 overflow-y-auto">
              <form onSubmit={handleAddSubmit} className="space-y-4">
                <div>
                  <label htmlFor="mataKuliah" className="block text-[10px] font-bold text-gray-400 uppercase tracking-widest mb-1">Mata Kuliah</label>
                  <input required id="mataKuliah" name="mataKuliah" value={newJadwal.mataKuliah} onChange={handleInputChange} className="w-full px-3 py-2 border border-gray-200 rounded-lg shadow-sm focus:ring-2 focus:ring-[#1E3A8A] focus:border-transparent text-sm font-medium" placeholder="Contoh: Pemrograman Web" />
                </div>
                <div className="grid grid-cols-2 gap-4">
                  <div>
                    <label htmlFor="waktuMulai" className="block text-[10px] font-bold text-gray-400 uppercase tracking-widest mb-1">Jam Mulai</label>
                    <input type="time" required id="waktuMulai" name="waktuMulai" value={newJadwal.waktuMulai} onChange={handleInputChange} className="w-full px-3 py-2 border border-gray-200 rounded-lg shadow-sm focus:ring-2 focus:ring-[#1E3A8A] focus:border-transparent text-sm font-medium" />
                  </div>
                  <div>
                    <label htmlFor="waktuSelesai" className="block text-[10px] font-bold text-gray-400 uppercase tracking-widest mb-1">Jam Selesai</label>
                    <input type="time" required id="waktuSelesai" name="waktuSelesai" value={newJadwal.waktuSelesai} onChange={handleInputChange} className="w-full px-3 py-2 border border-gray-200 rounded-lg shadow-sm focus:ring-2 focus:ring-[#1E3A8A] focus:border-transparent text-sm font-medium" />
                  </div>
                </div>
                <div className="grid grid-cols-2 gap-4">
                  <div>
                    <label htmlFor="ruangan" className="block text-[10px] font-bold text-gray-400 uppercase tracking-widest mb-1">Ruangan/Lokasi</label>
                    <input required id="ruangan" name="ruangan" value={newJadwal.ruangan} onChange={handleInputChange} className="w-full px-3 py-2 border border-gray-200 rounded-lg shadow-sm focus:ring-2 focus:ring-[#1E3A8A] focus:border-transparent text-sm font-medium" placeholder="Contoh: Lab Komputer" />
                  </div>
                  <div>
                    <label htmlFor="hari" className="block text-[10px] font-bold text-gray-400 uppercase tracking-widest mb-1">Hari</label>
                    <select required id="hari" name="hari" value={newJadwal.hari} onChange={handleInputChange} className="w-full px-3 py-2 border border-gray-200 rounded-lg shadow-sm focus:ring-2 focus:ring-[#1E3A8A] focus:border-transparent text-sm font-medium bg-white">
                      {urutanHari.map(h => <option key={h} value={h}>{h}</option>)}
                    </select>
                  </div>
                </div>
                <div>
                  <label htmlFor="dosen" className="block text-[10px] font-bold text-gray-400 uppercase tracking-widest mb-1">Nama Dosen</label>
                  <input required id="dosen" name="dosen" value={newJadwal.dosen} onChange={handleInputChange} className="w-full px-3 py-2 border border-gray-200 rounded-lg shadow-sm focus:ring-2 focus:ring-[#1E3A8A] focus:border-transparent text-sm font-medium" placeholder="Nama dosen pengampu" />
                </div>
                <div className="pt-4 border-t border-gray-100 flex justify-end gap-2">
                  <button type="button" onClick={() => setShowAddModal(false)} className="px-4 py-2 border border-gray-200 rounded-lg shadow-sm text-sm font-bold text-gray-600 bg-gray-50 hover:bg-gray-100 transition-colors">Batal</button>
                  <button type="submit" disabled={isSubmitting} className="px-4 py-2 border border-transparent rounded-lg shadow-md text-sm font-bold text-white bg-[#1E3A8A] hover:bg-blue-900 transition-colors disabled:opacity-50 flex items-center gap-2">
                    {isSubmitting ? (
                      <><div className="w-4 h-4 rounded-full border-2 border-white/30 border-t-white animate-spin" /> Menyimpan...</>
                    ) : 'Simpan Jadwal'}
                  </button>
                </div>
              </form>
            </div>
          </div>
        </div>
      )}

      {/* Edit Modal */}
      {showEditModal && editingJadwal && (
        <div className="fixed inset-0 z-50 flex items-center justify-center p-4 bg-black/50 backdrop-blur-sm">
          <div className="bg-white rounded-2xl shadow-2xl w-full max-w-md overflow-hidden flex flex-col max-h-full">
            <div className="px-6 py-4 border-b border-gray-100 bg-gray-50 flex justify-between items-center shrink-0">
              <h3 className="font-black text-slate-700 uppercase tracking-wider">Ubah Jadwal</h3>
              <button onClick={() => { setShowEditModal(false); setEditingJadwal(null); }} className="text-gray-400 hover:text-gray-600 transition-colors">
                <X className="w-5 h-5" />
              </button>
            </div>
            <div className="p-6 overflow-y-auto">
              <form onSubmit={handleEditSubmit} className="space-y-4">
                <div>
                  <label htmlFor="edit_mataKuliah" className="block text-[10px] font-bold text-gray-400 uppercase tracking-widest mb-1">Mata Kuliah</label>
                  <input required id="edit_mataKuliah" name="mataKuliah" value={editingJadwal.mataKuliah} onChange={handleEditInputChange} className="w-full px-3 py-2 border border-gray-200 rounded-lg shadow-sm focus:ring-2 focus:ring-[#1E3A8A] focus:border-transparent text-sm font-medium" placeholder="Contoh: Pemrograman Web" />
                </div>
                <div className="grid grid-cols-2 gap-4">
                  <div>
                    <label htmlFor="edit_waktuMulai" className="block text-[10px] font-bold text-gray-400 uppercase tracking-widest mb-1">Jam Mulai</label>
                    <input type="time" required id="edit_waktuMulai" name="waktuMulai" value={editingJadwal.waktuMulai} onChange={handleEditInputChange} className="w-full px-3 py-2 border border-gray-200 rounded-lg shadow-sm focus:ring-2 focus:ring-[#1E3A8A] focus:border-transparent text-sm font-medium" />
                  </div>
                  <div>
                    <label htmlFor="edit_waktuSelesai" className="block text-[10px] font-bold text-gray-400 uppercase tracking-widest mb-1">Jam Selesai</label>
                    <input type="time" required id="edit_waktuSelesai" name="waktuSelesai" value={editingJadwal.waktuSelesai} onChange={handleEditInputChange} className="w-full px-3 py-2 border border-gray-200 rounded-lg shadow-sm focus:ring-2 focus:ring-[#1E3A8A] focus:border-transparent text-sm font-medium" />
                  </div>
                </div>
                <div className="grid grid-cols-2 gap-4">
                  <div>
                    <label htmlFor="edit_ruangan" className="block text-[10px] font-bold text-gray-400 uppercase tracking-widest mb-1">Ruangan/Lokasi</label>
                    <input required id="edit_ruangan" name="ruangan" value={editingJadwal.ruangan} onChange={handleEditInputChange} className="w-full px-3 py-2 border border-gray-200 rounded-lg shadow-sm focus:ring-2 focus:ring-[#1E3A8A] focus:border-transparent text-sm font-medium" placeholder="Contoh: Lab Komputer" />
                  </div>
                  <div>
                    <label htmlFor="edit_hari" className="block text-[10px] font-bold text-gray-400 uppercase tracking-widest mb-1">Hari</label>
                    <select required id="edit_hari" name="hari" value={editingJadwal.hari} onChange={handleEditInputChange} className="w-full px-3 py-2 border border-gray-200 rounded-lg shadow-sm focus:ring-2 focus:ring-[#1E3A8A] focus:border-transparent text-sm font-medium bg-white">
                      {urutanHari.map(h => <option key={h} value={h}>{h}</option>)}
                    </select>
                  </div>
                </div>
                <div>
                  <label htmlFor="edit_dosen" className="block text-[10px] font-bold text-gray-400 uppercase tracking-widest mb-1">Nama Dosen</label>
                  <input required id="edit_dosen" name="dosen" value={editingJadwal.dosen} onChange={handleEditInputChange} className="w-full px-3 py-2 border border-gray-200 rounded-lg shadow-sm focus:ring-2 focus:ring-[#1E3A8A] focus:border-transparent text-sm font-medium" placeholder="Nama dosen pengampu" />
                </div>
                <div className="pt-4 border-t border-gray-100 flex justify-end gap-2">
                  <button type="button" onClick={() => { setShowEditModal(false); setEditingJadwal(null); }} className="px-4 py-2 border border-gray-200 rounded-lg shadow-sm text-sm font-bold text-gray-600 bg-gray-50 hover:bg-gray-100 transition-colors">Batal</button>
                  <button type="submit" disabled={isSubmitting} className="px-4 py-2 border border-transparent rounded-lg shadow-md text-sm font-bold text-white bg-[#1E3A8A] hover:bg-blue-900 transition-colors disabled:opacity-50 flex items-center gap-2">
                    {isSubmitting ? (
                      <><div className="w-4 h-4 rounded-full border-2 border-white/30 border-t-white animate-spin" /> Menyimpan...</>
                    ) : 'Simpan Perubahan'}
                  </button>
                </div>
              </form>
            </div>
          </div>
        </div>
      )}
    </div>
  );
}
