# 📋 Sicadas - Sistem Cadangan Data Sosial

Sistem informasi terpadu untuk manajemen data keluarga, Data Terpadu Kesejahteraan Sosial (DTSEN), Pengusulan Bansos, dan Penanganan PPKS (Penyandang Problema Kesejahteraan Sosial) berbasis web dengan dukungan real-time notifications dan fitur export/import data.


---

## 🌟 Fitur Utama

### 👥 Manajemen Data Keluarga
- CRUD data keluarga lengkap (Kepala Keluarga + Anggota)
- Upload & preview dokumen **Surat Kematian** (PDF)
- Pencarian & filter data real-time
- Tracking kondisi khusus (kehamilan, disabilitas, penyakit kronis)

### 📊 Data Terpadu Kesejahteraan Sosial (DTSEN)
- Manajemen data warga terpadu
- Kategorisasi desil kesejahteraan
- Integrasi dengan data keluarga

### 💰 Pengusulan Bantuan Sosial
- Dashboard statistik pengusulan per periode (Q1-Q4)
- Multi-level approval workflow (Staff → Verifikator → Admin)
- Status tracking real-time: `Belum` → `Layak` / `Tidak Layak`
- Riwayat bantuan per keluarga

### 🏥 Penanganan PPKS
- Pencatatan kasus PPKS
- Upload bukti foto dokumentasi
- Tracking status penanganan

### 📥 Export & Import Data
- Export CSV dengan header rapi (siap cetak/laporan)
- Import CSV dengan **auto reverse mapping** (header user-friendly ↔ kolom DB)
- Validasi data otomatis (tipe numerik, FK constraint, duplikat)
- Mode import: **UPSERT** (update/insert) atau **INSERT** murni

### 🔐 Autentikasi & Keamanan
- Multi-role: `Admin`, `Staff`, `Verifikator`
- JWT-based authentication
- Row-Level Security (RLS) di Supabase
- File validation & size limit

---

## Tampilan Responsif

- Navigasi staff dan verifikator menjadi menu yang dapat dibuka/tutup pada layar
  hingga 1024px; sidebar desktop tetap tersedia pada layar yang lebih lebar.
- Formulir, profil, filter, kartu statistik, dan tombol mengikuti lebar layar.
  Tabel lebar tetap mempertahankan semua kolom dan dapat digeser secara horizontal
  di area tabel, bukan menggeser seluruh halaman.
- Modal menggunakan tinggi viewport dinamis dan isi yang dapat digulir agar aksi
  tetap terjangkau pada layar pendek. Tab yang panjang dapat digeser horizontal.
- Aturan bersama berada di [responsive.css](frontend/src/responsive.css), dimuat
  setelah stylesheet halaman. Saat menambah grid, gunakan kelas bersama alih-alih
  menetapkan jumlah kolom melalui inline style.

Pemeriksaan tampilan: gunakan lebar 320px, 390px, 768px, 1024px, dan 1440px serta
orientasi landscape. Periksa seluruh langkah pendaftaran, navigasi setiap role,
filter/tabel, detail keluarga/aset, profil, dan modal panjang. Pastikan tidak ada
scroll horizontal di halaman; scroll horizontal tabel dan tab memang disengaja.

---

## 🛠️ Tech Stack

| Kategori | Teknologi |
|----------|-----------|
| **Frontend** | React 18, Vite, React Router |
| **Backend** | Python 3.10+, FastAPI, Uvicorn |
| **Database** | PostgreSQL (via Supabase) |
| **Storage** | Supabase Storage |
| **Auth** | Supabase Auth + JWT |
| **Styling** | CSS Custom / Tailwind |

---
