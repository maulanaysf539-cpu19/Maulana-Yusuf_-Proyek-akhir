# LostLink

**Sistem Informasi Lost & Found berbasis Python (Tkinter) untuk lingkungan kampus.**

Tugas Proyek Akhir — Mata Kuliah Pemrograman Desktop.

## Deskripsi

LostLink adalah aplikasi desktop yang membantu warga kampus melaporkan dan mencari
barang hilang/ditemukan, sehingga informasi tidak lagi tenggelam di grup chat.
Aplikasi menyediakan dashboard statistik, form pelaporan, pencarian dengan filter,
dan riwayat seluruh laporan — semua tersimpan di database SQLite lokal.

## Fitur Utama

- **Login** — autentikasi pengguna sebelum masuk aplikasi.
- **Dashboard** — jam digital real-time, statistik (barang hilang/ditemukan/dikembalikan/diproses),
  dan daftar laporan terbaru.
- **Form Barang Hilang & Ditemukan** — input nama, kategori, ciri-ciri, lokasi, dan tanggal.
- **Pencarian** — filter berdasarkan nama, kategori, dan status; ubah status langsung dari tabel hasil.
- **Riwayat Laporan** — rekap seluruh laporan yang pernah dibuat.

## Teknologi

- Python 3
- Tkinter + ttk (antarmuka)
- SQLite3 (database lokal, otomatis dibuat saat pertama dijalankan)
- PyInstaller (untuk packaging ke `.exe`)

## Cara Menjalankan

1. Pastikan Python 3.8+ sudah terinstal (Tkinter biasanya sudah termasuk).
2. Clone repository ini, lalu masuk ke foldernya.
3. Jalankan:
   ```bash
   python main.py
   ```
4. Login dengan akun default (dibuat otomatis saat pertama kali dijalankan):
   - **Username:** `admin`
   - **Password:** `admin123`

## Struktur Proyek

```
lostlink_app/
├── main.py                     # Entry point aplikasi
├── database.py                 # Setup SQLite & fungsi CRUD
├── style.py                    # Konstanta warna & style ttk
├── pages/
│   ├── login_page.py
│   ├── main_layout.py          # Sidebar + kontainer halaman
│   ├── dashboard_page.py
│   ├── lapor_hilang_page.py
│   ├── lapor_ditemukan_page.py
│   ├── pencarian_page.py
│   └── riwayat_page.py
├── requirements.txt
└── README.md
```

## Membuat File .exe (Windows)

```bash
pip install pyinstaller
pyinstaller --onefile --windowed --name LostLink main.py
```

File `.exe` akan muncul di folder `dist/`.

## Roadmap Pengembangan

- [x] Login & autentikasi
- [x] Dashboard dengan statistik & jam digital
- [x] Form pelaporan barang hilang & ditemukan
- [x] Pencarian dengan filter kategori/status
- [x] Riwayat laporan
- [ ] Notifikasi otomatis saat ada kecocokan barang hilang & ditemukan
- [ ] Upload foto barang
- [ ] Multi-level user (admin vs mahasiswa)
- [ ] Packaging final ke `.exe` untuk distribusi
