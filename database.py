"""
database.py
Mengelola koneksi SQLite dan semua operasi CRUD untuk aplikasi LostLink.
Database disimpan sebagai file lostlink.db di folder yang sama dengan aplikasi.
"""

import sqlite3
import os
from datetime import datetime

DB_NAME = os.path.join(os.path.dirname(os.path.abspath(__file__)), "lostlink.db")


def get_connection():
    conn = sqlite3.connect(DB_NAME)
    conn.row_factory = sqlite3.Row
    return conn


def init_db():
    """Membuat tabel jika belum ada, dan mengisi data awal (seed) jika database masih kosong."""
    conn = get_connection()
    cur = conn.cursor()

    cur.execute("""
        CREATE TABLE IF NOT EXISTS users (
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            username TEXT UNIQUE NOT NULL,
            password TEXT NOT NULL,
            nama_lengkap TEXT
        )
    """)

    cur.execute("""
        CREATE TABLE IF NOT EXISTS barang (
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            tipe TEXT NOT NULL CHECK(tipe IN ('hilang', 'ditemukan')),
            nama_barang TEXT NOT NULL,
            kategori TEXT,
            ciri_ciri TEXT,
            lokasi TEXT,
            tanggal TEXT,
            status TEXT NOT NULL DEFAULT 'Dicari',
            pelapor TEXT,
            dibuat_pada TEXT
        )
    """)

    conn.commit()

    # Seed user default supaya bisa langsung login
    cur.execute("SELECT COUNT(*) FROM users")
    if cur.fetchone()[0] == 0:
        cur.execute(
            "INSERT INTO users (username, password, nama_lengkap) VALUES (?, ?, ?)",
            ("admin", "admin123", "Admin LostLink"),
        )
        conn.commit()

    # Seed beberapa data contoh supaya dashboard tidak kosong saat pertama dijalankan
    cur.execute("SELECT COUNT(*) FROM barang")
    if cur.fetchone()[0] == 0:
        contoh = [
            ("hilang", "Dompet Hitam", "Dompet / Kartu", "Kulit warna hitam, ada kartu mahasiswa",
             "Kantin Fakultas", "2026-07-10", "Dicari", "Rani"),
            ("ditemukan", "Tas Ransel Abu-abu", "Aksesoris", "Merek Eiger, ada bercak putih di depan",
             "Perpustakaan", "2026-07-10", "Ditemukan", "Petugas Perpus"),
            ("hilang", "Smartphone Xiaomi", "Elektronik", "Warna biru, casing bening retak",
             "Lab Komputer", "2026-07-09", "Dicari", "Budi"),
            ("ditemukan", "Kunci Motor", "Aksesoris", "Gantungan kunci warna kuning",
             "Parkiran", "2026-07-09", "Ditemukan", "Satpam"),
            ("hilang", "Laptop ASUS", "Elektronik", "Stiker himpunan di tutup laptop",
             "Ruang Seminar", "2026-07-08", "Dikembalikan", "Sinta"),
        ]
        for c in contoh:
            cur.execute("""
                INSERT INTO barang (tipe, nama_barang, kategori, ciri_ciri, lokasi, tanggal, status, pelapor, dibuat_pada)
                VALUES (?, ?, ?, ?, ?, ?, ?, ?, ?)
            """, (*c, datetime.now().strftime("%Y-%m-%d %H:%M:%S")))
        conn.commit()

    conn.close()


def cek_login(username, password):
    conn = get_connection()
    cur = conn.cursor()
    cur.execute("SELECT * FROM users WHERE username=? AND password=?", (username, password))
    row = cur.fetchone()
    conn.close()
    return row


def tambah_barang(tipe, nama_barang, kategori, ciri_ciri, lokasi, tanggal, pelapor="User"):
    status_awal = "Dicari" if tipe == "hilang" else "Ditemukan"
    conn = get_connection()
    cur = conn.cursor()
    cur.execute("""
        INSERT INTO barang (tipe, nama_barang, kategori, ciri_ciri, lokasi, tanggal, status, pelapor, dibuat_pada)
        VALUES (?, ?, ?, ?, ?, ?, ?, ?, ?)
    """, (tipe, nama_barang, kategori, ciri_ciri, lokasi, tanggal, status_awal, pelapor,
          datetime.now().strftime("%Y-%m-%d %H:%M:%S")))
    conn.commit()
    conn.close()


def get_statistik():
    """Mengembalikan jumlah barang per status untuk ditampilkan di dashboard."""
    conn = get_connection()
    cur = conn.cursor()
    hasil = {}
    cur.execute("SELECT COUNT(*) FROM barang WHERE tipe='hilang'")
    hasil["hilang"] = cur.fetchone()[0]
    cur.execute("SELECT COUNT(*) FROM barang WHERE tipe='ditemukan'")
    hasil["ditemukan"] = cur.fetchone()[0]
    cur.execute("SELECT COUNT(*) FROM barang WHERE status='Dikembalikan'")
    hasil["dikembalikan"] = cur.fetchone()[0]
    cur.execute("SELECT COUNT(*) FROM barang WHERE status='Dicari'")
    hasil["diproses"] = cur.fetchone()[0]
    conn.close()
    return hasil


def get_laporan_terbaru(limit=5):
    conn = get_connection()
    cur = conn.cursor()
    cur.execute("SELECT * FROM barang ORDER BY id DESC LIMIT ?", (limit,))
    rows = cur.fetchall()
    conn.close()
    return rows


def cari_barang(kata_kunci="", kategori="Semua", status="Semua"):
    query = "SELECT * FROM barang WHERE nama_barang LIKE ?"
    params = [f"%{kata_kunci}%"]
    if kategori and kategori != "Semua":
        query += " AND kategori=?"
        params.append(kategori)
    if status and status != "Semua":
        query += " AND status=?"
        params.append(status)
    query += " ORDER BY id DESC"

    conn = get_connection()
    cur = conn.cursor()
    cur.execute(query, params)
    rows = cur.fetchall()
    conn.close()
    return rows


def update_status(barang_id, status_baru):
    conn = get_connection()
    cur = conn.cursor()
    cur.execute("UPDATE barang SET status=? WHERE id=?", (status_baru, barang_id))
    conn.commit()
    conn.close()


def get_semua_riwayat():
    conn = get_connection()
    cur = conn.cursor()
    cur.execute("SELECT * FROM barang ORDER BY id DESC")
    rows = cur.fetchall()
    conn.close()
    return rows
