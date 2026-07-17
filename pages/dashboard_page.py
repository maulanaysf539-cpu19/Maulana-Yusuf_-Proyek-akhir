import tkinter as tk
from tkinter import ttk
from datetime import datetime

import database
import style


class StatCard(ttk.Frame):
    def __init__(self, parent, judul, nilai, bg, fg, icon):
        super().__init__(parent, style="Card.TFrame", padding=16)
        top = ttk.Frame(self, style="Card.TFrame")
        top.pack(fill="x")
        badge = tk.Label(top, text=icon, bg=bg, fg=fg, font=("Segoe UI", 14),
                          width=2, height=1)
        badge.pack(side="left")
        ttk.Label(self, text=judul, style="Card.TLabel",
                  foreground=style.TEXT_MUTED, font=("Segoe UI", 9)).pack(anchor="w", pady=(10, 0))
        self.label_nilai = ttk.Label(self, text=str(nilai), style="Card.TLabel",
                                      font=("Segoe UI", 20, "bold"))
        self.label_nilai.pack(anchor="w")
        ttk.Label(self, text="Total Laporan", style="Card.TLabel",
                  foreground=style.TEXT_MUTED, font=("Segoe UI", 8)).pack(anchor="w")

    def set_nilai(self, nilai):
        self.label_nilai.configure(text=str(nilai))


class DashboardPage(ttk.Frame):
    def __init__(self, parent, controller):
        super().__init__(parent, style="TFrame", padding=24)
        self.controller = controller

        header = ttk.Frame(self, style="TFrame")
        header.pack(fill="x")

        left = ttk.Frame(header, style="TFrame")
        left.pack(side="left")
        self.label_welcome = ttk.Label(left, text="Selamat Datang, User", style="Title.TLabel")
        self.label_welcome.pack(anchor="w")
        ttk.Label(left, text="Kelola informasi barang hilang dan barang ditemukan dengan mudah.",
                  style="Muted.TLabel").pack(anchor="w")

        right = ttk.Frame(header, style="Card.TFrame", padding=10)
        right.pack(side="right")
        self.label_jam = ttk.Label(right, text="--:--:--", style="Card.TLabel",
                                    font=("Segoe UI", 14, "bold"), foreground=style.PRIMARY)
        self.label_jam.pack()
        self.label_tanggal = ttk.Label(right, text="", style="Card.TLabel",
                                        font=("Segoe UI", 8))
        self.label_tanggal.pack()

        # ---------- Kartu statistik ----------
        stat_frame = ttk.Frame(self, style="TFrame")
        stat_frame.pack(fill="x", pady=20)
        for i in range(4):
            stat_frame.columnconfigure(i, weight=1)

        self.card_hilang = StatCard(stat_frame, "Barang Hilang", 0, style.RED_BG, style.RED_TEXT, "⚠")
        self.card_ditemukan = StatCard(stat_frame, "Barang Ditemukan", 0, style.GREEN_BG, style.GREEN_TEXT, "🔒")
        self.card_kembali = StatCard(stat_frame, "Berhasil Dikembalikan", 0, style.BLUE_BG, style.BLUE_TEXT, "✔")
        self.card_proses = StatCard(stat_frame, "Sedang Diproses", 0, style.AMBER_BG, style.AMBER_TEXT, "⏱")

        self.card_hilang.grid(row=0, column=0, sticky="nsew", padx=6)
        self.card_ditemukan.grid(row=0, column=1, sticky="nsew", padx=6)
        self.card_kembali.grid(row=0, column=2, sticky="nsew", padx=6)
        self.card_proses.grid(row=0, column=3, sticky="nsew", padx=6)

        # ---------- Bawah: laporan terbaru + menu cepat ----------
        bottom = ttk.Frame(self, style="TFrame")
        bottom.pack(fill="both", expand=True)
        bottom.columnconfigure(0, weight=2)
        bottom.columnconfigure(1, weight=1)
        bottom.rowconfigure(0, weight=1)

        laporan_box = ttk.Frame(bottom, style="Card.TFrame", padding=16)
        laporan_box.grid(row=0, column=0, sticky="nsew", padx=(0, 8))
        ttk.Label(laporan_box, text="Laporan Terbaru", style="Card.TLabel",
                  font=style.FONT_BOLD).pack(anchor="w", pady=(0, 8))

        self.tree = ttk.Treeview(laporan_box, columns=("barang", "lokasi", "status", "tanggal"),
                                  show="headings", height=6)
        for col, judul, lebar in (("barang", "Barang", 160), ("lokasi", "Lokasi", 120),
                                   ("status", "Status", 100), ("tanggal", "Tanggal", 100)):
            self.tree.heading(col, text=judul)
            self.tree.column(col, width=lebar)
        self.tree.pack(fill="both", expand=True)

        menu_box = ttk.Frame(bottom, style="Card.TFrame", padding=16)
        menu_box.grid(row=0, column=1, sticky="nsew", padx=(8, 0))
        ttk.Label(menu_box, text="Menu Cepat", style="Card.TLabel",
                  font=style.FONT_BOLD).pack(anchor="w", pady=(0, 8))

        menu_cepat = [
            ("⚠  Laporkan Barang Hilang", "LaporHilangPage"),
            ("🔒  Laporkan Barang Ditemukan", "LaporDitemukanPage"),
            ("🔍  Cari Barang", "PencarianPage"),
            ("📋  Riwayat Laporan", "RiwayatPage"),
        ]
        for label, target in menu_cepat:
            ttk.Button(menu_box, text=label, style="Primary.TButton",
                       command=lambda t=target: self.controller.main_layout.tampilkan_page(t)
                       ).pack(fill="x", pady=4)

        self._update_jam()

    def _update_jam(self):
        now = datetime.now()
        self.label_jam.configure(text=now.strftime("%H:%M:%S"))
        self.label_tanggal.configure(text=now.strftime("%A, %d %B %Y"))
        self.after(1000, self._update_jam)

    def tampil(self):
        """Dipanggil setiap kali dashboard ditampilkan; refresh data dari database."""
        nama = self.controller.current_user or "User"
        self.label_welcome.configure(text=f"Selamat Datang, {nama}")

        stat = database.get_statistik()
        self.card_hilang.set_nilai(stat["hilang"])
        self.card_ditemukan.set_nilai(stat["ditemukan"])
        self.card_kembali.set_nilai(stat["dikembalikan"])
        self.card_proses.set_nilai(stat["diproses"])

        for row in self.tree.get_children():
            self.tree.delete(row)
        for b in database.get_laporan_terbaru(6):
            self.tree.insert("", "end", values=(b["nama_barang"], b["lokasi"], b["status"], b["tanggal"]))
