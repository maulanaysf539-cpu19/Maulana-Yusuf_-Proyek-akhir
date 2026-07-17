import tkinter as tk
from tkinter import ttk, messagebox
from datetime import date

import database
import style

KATEGORI = ["Elektronik", "Dompet / Kartu", "Aksesoris", "Dokumen", "Lainnya"]


class LaporHilangPage(ttk.Frame):
    def __init__(self, parent, controller):
        super().__init__(parent, style="TFrame", padding=24)
        self.controller = controller

        ttk.Label(self, text="⚠  Form Barang Hilang", style="Title.TLabel",
                  font=("Segoe UI", 16, "bold")).pack(anchor="w")
        ttk.Label(self, text="Laporkan barang yang hilang agar mudah dilacak oleh warga kampus lain.",
                  style="Muted.TLabel").pack(anchor="w", pady=(0, 16))

        card = ttk.Frame(self, style="Card.TFrame", padding=24)
        card.pack(fill="x")

        self.var_nama = tk.StringVar()
        self.var_kategori = tk.StringVar(value=KATEGORI[0])
        self.var_lokasi = tk.StringVar()
        self.var_tanggal = tk.StringVar(value=date.today().isoformat())

        self._field(card, "Nama Barang", self.var_nama)

        ttk.Label(card, text="Kategori", style="Card.TLabel").pack(anchor="w", pady=(10, 4))
        ttk.Combobox(card, textvariable=self.var_kategori, values=KATEGORI,
                     state="readonly").pack(fill="x")

        ttk.Label(card, text="Ciri-Ciri Barang", style="Card.TLabel").pack(anchor="w", pady=(10, 4))
        self.text_ciri = tk.Text(card, height=3, font=style.FONT_LABEL)
        self.text_ciri.pack(fill="x")

        baris = ttk.Frame(card, style="Card.TFrame")
        baris.pack(fill="x", pady=(10, 0))
        baris.columnconfigure(0, weight=1)
        baris.columnconfigure(1, weight=1)

        kiri = ttk.Frame(baris, style="Card.TFrame")
        kiri.grid(row=0, column=0, sticky="ew", padx=(0, 8))
        ttk.Label(kiri, text="Lokasi Kehilangan", style="Card.TLabel").pack(anchor="w", pady=(0, 4))
        ttk.Entry(kiri, textvariable=self.var_lokasi).pack(fill="x")

        kanan = ttk.Frame(baris, style="Card.TFrame")
        kanan.grid(row=0, column=1, sticky="ew", padx=(8, 0))
        ttk.Label(kanan, text="Tanggal Kehilangan (YYYY-MM-DD)", style="Card.TLabel").pack(anchor="w", pady=(0, 4))
        ttk.Entry(kanan, textvariable=self.var_tanggal).pack(fill="x")

        ttk.Button(card, text="SIMPAN LAPORAN", style="Primary.TButton",
                   command=self.simpan).pack(fill="x", pady=(20, 0), ipady=4)

    def _field(self, parent, label, var):
        ttk.Label(parent, text=label, style="Card.TLabel").pack(anchor="w", pady=(0, 4))
        ttk.Entry(parent, textvariable=var).pack(fill="x")

    def simpan(self):
        nama = self.var_nama.get().strip()
        lokasi = self.var_lokasi.get().strip()
        tanggal = self.var_tanggal.get().strip()
        ciri = self.text_ciri.get("1.0", tk.END).strip()

        if not nama or not lokasi:
            messagebox.showwarning("LostLink", "Nama barang dan lokasi wajib diisi.")
            return

        database.tambah_barang(
            tipe="hilang",
            nama_barang=nama,
            kategori=self.var_kategori.get(),
            ciri_ciri=ciri,
            lokasi=lokasi,
            tanggal=tanggal,
            pelapor=self.controller.current_user or "User",
        )
        messagebox.showinfo("LostLink", "Laporan barang hilang berhasil disimpan.")

        self.var_nama.set("")
        self.var_lokasi.set("")
        self.text_ciri.delete("1.0", tk.END)
        self.var_tanggal.set(date.today().isoformat())

        self.controller.main_layout.tampilkan_page("DashboardPage")
