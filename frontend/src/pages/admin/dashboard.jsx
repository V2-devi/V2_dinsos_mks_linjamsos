import React, { useState, useEffect } from "react";
import { useNavigate } from "react-router-dom";
import axios from "axios"; //
import "./dashboard.css"; 
import ResponsiveSidebar from "../../components/layout/ResponsiveSidebar";

import logoSicadas from "../../assets/logo_sicadas_col.png";

function AdminDashboard() {
  const navigate = useNavigate();
  const API_URL = import.meta.env.VITE_API_URL;

  // === STATE NOTIFIKASI & MODAL PERSETUJUAN ===
  const [isNotifOpen, setIsNotifOpen] = useState(false);
  const [isApprovalModalOpen, setIsApprovalModalOpen] = useState(false);
  const [selectedApproval, setSelectedApproval] = useState(null);
  const [isSuccessModalOpen, setIsSuccessModalOpen] = useState(false);

  // === STATE DATA PENGGUNA (DARI DATABASE) ===
  const [users, setUsers] = useState([]);
  const [currentAdmin, setCurrentAdmin] = useState({
    nama_lengkap: "Administrator",
    nip: "-"
  });

  useEffect(() => {
    fetchUsers();
  }, []);

  useEffect(() => {
    const savedUserData = localStorage.getItem("user");
    if (!savedUserData) return;

    try {
      const savedUser = JSON.parse(savedUserData);
      setCurrentAdmin({
        nama_lengkap: savedUser.nama_lengkap || "Administrator",
        nip: savedUser.nip || "-"
      });
    } catch (error) {
      console.error("Gagal membaca profil admin:", error);
    }
  }, []);

const fetchUsers = async () => {
    try {
      // Coba fetch dari API dulu
      const res = await axios.get(`${API_URL}/admin/users`);
      const data = Array.isArray(res.data) ? res.data : Array.isArray(res.data?.data) ? res.data.data : null;
      if (data) {
        setUsers(data);
        localStorage.setItem("localUsers", JSON.stringify(data));
      }
    } catch (err) {
      console.warn("Backend mati. Memuat data Dashboard dari memori lokal...");
      // ✅ PERBAIKAN: Jika API mati, tarik data dari form DataUser tadi
      const savedUsers = JSON.parse(localStorage.getItem("localUsers")) || [];
      setUsers(savedUsers);
    }
  };

  // ✅ PERBAIKAN: Kalkulasi aman untuk membaca data lama (pending/approved) maupun baru (menunggu/disetujui)
  const totaldisetujui = users.filter(u => {
    const s = String(u.status_akun || u.status || "").toLowerCase();
    return s === "disetujui" || s === "approved";
  }).length;

  const totalmenunggu = users.filter(u => {
    const s = String(u.status_akun || u.status || "").toLowerCase();
    return s === "menunggu" || s === "pending" || s === "tidak aktif" || s === "";
  }).length;
  // === HANDLER FUNGSI ===
  const handleOpenApproval = (account) => {
    navigate("/datauser", { state: { filterStatus: "Menunggu" } });
    setIsNotifOpen(false);
    };

  const handleApproveAccount = () => {
    const newActiveUser = { ...selectedApproval, status_akun: "disetujui", id: Date.now() };
    setUsers([newActiveUser, ...users]); 
    setPendingAccounts(pendingAccounts.filter(acc => acc.id !== selectedApproval.id)); 
    setIsApprovalModalOpen(false);
    showSuccess();
  };

  const handleRejectAccount = () => {
    setPendingAccounts(pendingAccounts.filter(acc => acc.id !== selectedApproval.id));
    setIsApprovalModalOpen(false);
    showSuccess();
  };

  const showSuccess = () => {
    setIsSuccessModalOpen(true);
    setTimeout(() => setIsSuccessModalOpen(false), 2500);
  };

  return (
    <div className="staff-layout admin-dashboard-layout relative">
      <ResponsiveSidebar>
        <div className="sidebar-brand admin-sidebar-brand">
          <img src={logoSicadas} alt="Logo SICADAS" className="sidebar-logo" />
        </div>

        <button
          type="button"
          className="sidebar-profile admin-sidebar-profile"
          onClick={() => navigate("/adminprofile")}
          title="Lihat profil admin"
        >
          <div className="profile-avatar-small">
            <svg viewBox="0 0 24 24" fill="none" stroke="currentColor" strokeWidth="1.5">
              <circle cx="12" cy="8" r="4"></circle>
              <path d="M4 20c0-4 4-7 8-7s8 3 8 7"></path>
            </svg>
          </div>
          <div className="profile-info">
            <span className="profile-name">{currentAdmin.nama_lengkap}</span>
            <span className="profile-nik">{currentAdmin.nip}</span>
          </div>
        </button>

        <nav className="sidebar-menu">
          <button className="menu-item active" onClick={() => navigate("/admin")}>
            <svg className="menu-icon" width="20" height="20" fill="none" stroke="currentColor" strokeWidth="2" viewBox="0 0 24 24">
              <path strokeLinecap="round" strokeLinejoin="round" d="M4 6a2 2 0 012-2h2a2 2 0 012 2v2a2 2 0 01-2 2H6a2 2 0 01-2-2V6zM14 6a2 2 0 012-2h2a2 2 0 012 2v2a2 2 0 01-2 2h-2a2 2 0 01-2-2V6zM4 16a2 2 0 012-2h2a2 2 0 012 2v2a2 2 0 01-2 2H6a2 2 0 01-2-2v-2zM14 16a2 2 0 012-2h2a2 2 0 012 2v2a2 2 0 01-2 2h-2a2 2 0 01-2-2v-2z"></path>
            </svg>
            Dashboard Utama
          </button>
          <button className="menu-item" onClick={() => navigate("/datauser")}>
            <svg className="menu-icon" width="20" height="20" fill="none" stroke="currentColor" strokeWidth="2" viewBox="0 0 24 24">
              <path strokeLinecap="round" strokeLinejoin="round" d="M16 21v-2a4 4 0 00-4-4H8a4 4 0 00-4 4v2m16 0v-2a4 4 0 00-3-3.87M12 7a4 4 0 11-8 0 4 4 0 018 0zm8 4a4 4 0 10-3-6.87"></path>
            </svg>
            Data Pengguna
          </button>
          <button className="menu-item admin-logout-item" onClick={() => navigate("/login")}>
            <svg className="menu-icon" width="20" height="20" fill="none" stroke="currentColor" strokeWidth="2" viewBox="0 0 24 24">
              <path strokeLinecap="round" strokeLinejoin="round" d="M17 16l4-4m0 0l-4-4m4 4H7m6 4v1a3 3 0 01-3 3H6a3 3 0 01-3-3V7a3 3 0 013-3h4a3 3 0 013 3v1"></path>
            </svg>
            Keluar
          </button>
        </nav>
      </ResponsiveSidebar>

      <main className="main-content admin-dashboard-main">
        <header className="main-header">
          <h1 className="header-title">Dashboard Admin</h1>
        </header>

        <div className="content-body admin-dashboard-content">
        {/* ================= WELCOME BANNER ================= */}
        <div className="welcome-banner">
          <div className="banner-text">
            <h2>SELAMAT DATANG DI SISTEM ADMIN</h2>
            <button className="btn-light-outline" onClick={() => navigate("/adminprofile")}>
              Lihat Akun Anda &rarr;
            </button>
          </div>
          <div className="banner-icon">
            <svg width="90" height="90" viewBox="0 0 24 24" fill="none" stroke="currentColor" strokeWidth="1.5">
              <path strokeLinecap="round" strokeLinejoin="round" d="M20 21v-2a4 4 0 0 0-4-4H8a4 4 0 0 0-4 4v2"></path>
              <circle cx="12" cy="7" r="4" strokeLinecap="round" strokeLinejoin="round"></circle>
            </svg>
          </div>
        </div>

        {/* STATS CARDS */}
        <div className="stats-container">
          <div className="stat-card">
            <h3>Pengguna Disetujui</h3>
            <div className="stat-value text-green">{totaldisetujui}</div>
          </div>
          <div className="stat-card">
            <h3>Pengguna Menunggu</h3>
            <div className="stat-value text-red">{totalmenunggu}</div>
          </div>
        </div>

        {/* DATA TABLE PENGGUNA */}
        <h3 className="section-title">Daftar Pengguna</h3>
        <div className="table-responsive">
          <table className="admin-table">
            <thead>
              <tr>
                <th>NIP</th>
                <th>Role</th>
                <th>Nama Lengkap</th>
                <th>Wilayah Kerja</th>
                <th>Email</th>
                <th>Alamat</th>
                <th style={{ textAlign: 'center' }}>Status Pegawai</th>
                <th style={{ textAlign: "center" }}>Aksi</th>
              </tr>
            </thead>
            <tbody>
              {/* Tampilkan maksimal 5 pengguna di Dashboard */}
              {users.slice(0, 5).map((user) => (
                <tr key={user.id || Math.random()}>
                  <td>{user.nip || "-"}</td>
                  <td>
                    <span className="admin-role-badge" style={{ padding: '4px 10px', borderRadius: '6px', fontSize: '11px', fontWeight: '700', backgroundColor: user.role === 'verifikator' ? '#fef08a' : user.role === 'admin' ? '#fecaca' : '#e0e7ff', color: user.role === 'verifikator' ? '#a16207' : user.role === 'admin' ? '#b91c1c' : '#1d4ed8' }}>
                      {user.role || "staff"}
                    </span>
                  </td>
                  <td style={{ fontWeight: '600' }}>{user.nama_lengkap || "-"}</td>
                  <td>{user.wilayah_kerja}</td>
                  <td>{user.email || "-"}</td>
                  <td>{user.alamat || "-"}</td>
                 <td style={{ textAlign: 'center' }}>
                        <span className={`status-badge ${
                          String(user.status_akun || user.status || "").toLowerCase() === "disetujui" || 
                          String(user.status_akun || user.status || "").toLowerCase() === "approved" 
                            ? "badge-active" : "badge-inactive"
                        }`}>
                          {String(user.status_akun || user.status || "").toLowerCase() === "disetujui" || 
                           String(user.status_akun || user.status || "").toLowerCase() === "approved" 
                            ? "Disetujui" : "Menunggu"}
                        </span>
                      </td>
                  <td style={{ textAlign: "center" }}>                    
                    <div style={{ display: 'flex', gap: '8px', alignItems: 'center' }}>
                    {/* TOMBOL EDIT */}
                    <button onClick={() => navigate("/datauser")} className="btn-action-modern btn-edit-modern" title="Edit Pegawai">
                      <svg width="18" height="18" fill="none" stroke="currentColor" strokeWidth="2" viewBox="0 0 24 24">
                        <path strokeLinecap="round" strokeLinejoin="round" d="M11 5H6a2 2 0 00-2 2v11a2 2 0 002 2h11a2 2 0 002-2v-5m-1.414-9.414a2 2 0 112.828 2.828L11.828 15H9v-2.828l8.586-8.586z" />
                      </svg>
                    </button>

                    {/* TOMBOL HAPUS */}
                    <button onClick={() => navigate("/datauser")} className="btn-action-modern btn-delete-modern" title="Hapus Pegawai">
                      <svg width="18" height="18" fill="none" stroke="currentColor" strokeWidth="2" viewBox="0 0 24 24">
                        <path strokeLinecap="round" strokeLinejoin="round" d="M19 7l-.867 12.142A2 2 0 0116.138 21H7.862a2 2 0 01-1.995-1.858L5 7m5 4v6m4-6v6m1-10V4a1 1 0 00-1-1h-4a1 1 0 00-1 1v3M4 7h16" />
                      </svg>
                    </button>
                    </div>
                  </td>
                </tr>
              ))}
              {users.length === 0 && (
                <tr><td colSpan="8" style={{ textAlign: 'center', padding: '20px' }}>Memuat data pengguna...</td></tr>
              )}
            </tbody>
          </table>
        </div>
        
        {/* TOMBOL LIHAT SELENGKAPNYA */}
        <div className="table-footer">
          <button className="btn-outline" onClick={() => navigate("/datauser")}>
            Lihat Selengkapnya &rarr;
          </button>
        </div>
        </div>
      </main>

      {/* ================= MODAL SUKSES ================= */}
      {isSuccessModalOpen && (
        <div className="modal-overlay" onClick={() => setIsSuccessModalOpen(false)}>
          <div className="modal-content modal-success" style={{ maxWidth: '400px' }} onClick={(e) => e.stopPropagation()}>
            <div className="modal-body text-center" style={{ padding: '40px 20px', textAlign: 'center' }}>
              <div className="success-icon-circle" style={{width: '60px', height: '60px', backgroundColor: '#22c55e', color: 'white', borderRadius: '50%', display: 'flex', alignItems: 'center', justifyContent: 'center', margin: '0 auto 20px auto', boxShadow: '0 4px 10px rgba(34, 197, 94, 0.3)'}}>
                <svg width="40" height="40" fill="none" stroke="currentColor" strokeWidth="3" viewBox="0 0 24 24"><path strokeLinecap="round" strokeLinejoin="round" d="M5 13l4 4L19 7"></path></svg>
              </div>
              <h2 style={{ color: '#234a66', fontSize: '22px', fontWeight: '800', margin: '0 0 8px 0' }}>Tindakan Berhasil!</h2>
              <p style={{ color: '#475569', fontSize: '13px', fontWeight: '500', margin: '0' }}>Data sistem telah diperbarui.</p>
            </div>
          </div>
        </div>
      )}

    </div>
  );
}

export default AdminDashboard;