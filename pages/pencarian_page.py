import tkinter as tk
from tkinter import ttk, messagebox

import database

KATEGORI = ["Semua", "Elektronik", "Dompet / Kartu", "Aksesoris", "Dokumen", "Lainnya"]
STATUS = ["Semua", "Dicari", "Ditemukan", "Dikembalikan"]


class PencarianPage(ttk.Frame):
    def __init__(self, parent, controller):
        super().__init__(parent, style="TFrame", padding=24)
        self.controller = controller

        ttk.Label(self, text="🔍  Pencarian Barang", style="Title.TLabel",
                  font=("Segoe UI", 16, "bold")).pack(anchor="w")
        ttk.Label(self, text="Cari berdasarkan nama, kategori, atau status barang.",
                  style="Muted.TLabel").pack(anchor="w", pady=(0, 16))

        filter_card = ttk.Frame(self, style="Card.TFrame", padding=16)
        filter_card.pack(fill="x")

        self.var_kata_kunci = tk.StringVar()
        self.var_kategori = tk.StringVar(value="Semua")
        self.var_status = tk.StringVar(value="Semua")

        ttk.Label(filter_card, text="Nama Barang", style="Card.TLabel").grid(row=0, column=0, sticky="w")
        ttk.Entry(filter_card, textvariable=self.var_kata_kunci, width=30).grid(row=1, column=0, padx=(0, 10))

        ttk.Label(filter_card, text="Kategori", style="Card.TLabel").grid(row=0, column=1, sticky="w")
        ttk.Combobox(filter_card, textvariable=self.var_kategori, values=KATEGORI,
                     state="readonly", width=16).grid(row=1, column=1, padx=(0, 10))

        ttk.Label(filter_card, text="Status", style="Card.TLabel").grid(row=0, column=2, sticky="w")
        ttk.Combobox(filter_card, textvariable=self.var_status, values=STATUS,
                     state="readonly", width=16).grid(row=1, column=2, padx=(0, 10))

        ttk.Button(filter_card, text="CARI", style="Primary.TButton",
                   command=self.cari).grid(row=1, column=3, padx=(10, 0))

        hasil_card = ttk.Frame(self, style="Card.TFrame", padding=16)
        hasil_card.pack(fill="both", expand=True, pady=(16, 0))

        cols = ("nama", "kategori", "lokasi", "status", "tanggal")
        self.tree = ttk.Treeview(hasil_card, columns=cols, show="headings", height=14)
        judul = {"nama": "Barang", "kategori": "Kategori", "lokasi": "Lokasi",
                 "status": "Status", "tanggal": "Tanggal"}
        for c in cols:
            self.tree.heading(c, text=judul[c])
            self.tree.column(c, width=130)
        self.tree.pack(fill="both", expand=True)
        self.tree.bind("<Double-1>", self.ubah_status)

        ttk.Label(self, text="Tip: klik dua kali pada baris untuk mengubah status barang.",
                  style="Muted.TLabel", font=("Segoe UI", 8)).pack(anchor="w", pady=(6, 0))

        self.data_id_map = {}

    def tampil(self):
        self.cari()

    def cari(self):
        rows = database.cari_barang(
            kata_kunci=self.var_kata_kunci.get().strip(),
            kategori=self.var_kategori.get(),
            status=self.var_status.get(),
        )
        for r in self.tree.get_children():
            self.tree.delete(r)
        self.data_id_map = {}
        for b in rows:
            item = self.tree.insert("", "end", values=(b["nama_barang"], b["kategori"],
                                                        b["lokasi"], b["status"], b["tanggal"]))
            self.data_id_map[item] = b["id"]

    def ubah_status(self, event):
        selected = self.tree.selection()
        if not selected:
            return
        item = selected[0]
        barang_id = self.data_id_map.get(item)
        if not barang_id:
            return

        top = tk.Toplevel(self)
        top.title("Ubah Status")
        top.geometry("260x140")
        ttk.Label(top, text="Pilih status baru:").pack(pady=(14, 6))
        var = tk.StringVar(value=STATUS[1])
        combo = ttk.Combobox(top, textvariable=var, values=STATUS[1:], state="readonly")
        combo.pack()

        def simpan():
            database.update_status(barang_id, var.get())
            top.destroy()
            self.cari()
            messagebox.showinfo("LostLink", "Status barang diperbarui.")

        ttk.Button(top, text="Simpan", command=simpan).pack(pady=14)
