from tkinter import ttk

import database


class RiwayatPage(ttk.Frame):
    def __init__(self, parent, controller):
        super().__init__(parent, style="TFrame", padding=24)
        self.controller = controller

        ttk.Label(self, text="📋  Riwayat Laporan", style="Title.TLabel",
                  font=("Segoe UI", 16, "bold")).pack(anchor="w")
        ttk.Label(self, text="Seluruh riwayat laporan barang hilang dan ditemukan.",
                  style="Muted.TLabel").pack(anchor="w", pady=(0, 16))

        card = ttk.Frame(self, style="Card.TFrame", padding=16)
        card.pack(fill="both", expand=True)

        cols = ("tipe", "nama", "kategori", "lokasi", "status", "tanggal", "pelapor")
        self.tree = ttk.Treeview(card, columns=cols, show="headings", height=16)
        judul = {"tipe": "Tipe", "nama": "Barang", "kategori": "Kategori", "lokasi": "Lokasi",
                 "status": "Status", "tanggal": "Tanggal", "pelapor": "Pelapor"}
        for c in cols:
            self.tree.heading(c, text=judul[c])
            self.tree.column(c, width=110)
        self.tree.pack(fill="both", expand=True)

    def tampil(self):
        for r in self.tree.get_children():
            self.tree.delete(r)
        for b in database.get_semua_riwayat():
            tipe = "Hilang" if b["tipe"] == "hilang" else "Ditemukan"
            self.tree.insert("", "end", values=(tipe, b["nama_barang"], b["kategori"],
                                                 b["lokasi"], b["status"], b["tanggal"], b["pelapor"]))
