import tkinter as tk
from tkinter import ttk

import style
from pages.dashboard_page import DashboardPage
from pages.lapor_hilang_page import LaporHilangPage
from pages.lapor_ditemukan_page import LaporDitemukanPage
from pages.pencarian_page import PencarianPage
from pages.riwayat_page import RiwayatPage


class MainLayout(ttk.Frame):
    """
    Kerangka tampilan setelah login: sidebar navigasi di kiri (biru, mirip mockup)
    dan area konten di kanan yang berganti-ganti sesuai menu yang dipilih.
    """

    MENU = [
        ("DashboardPage", "🏠  Dashboard"),
        ("LaporHilangPage", "⚠️  Barang Hilang"),
        ("LaporDitemukanPage", "🔒  Barang Ditemukan"),
        ("PencarianPage", "🔍  Pencarian"),
        ("RiwayatPage", "📋  Riwayat Laporan"),
    ]

    def __init__(self, parent, controller):
        super().__init__(parent, style="TFrame")
        self.controller = controller
        self.sidebar_buttons = {}

        self.columnconfigure(1, weight=1)
        self.rowconfigure(0, weight=1)

        # ---------- Sidebar ----------
        sidebar = ttk.Frame(self, style="Sidebar.TFrame", width=220)
        sidebar.grid(row=0, column=0, sticky="ns")
        sidebar.grid_propagate(False)

        header = ttk.Frame(sidebar, style="Sidebar.TFrame", padding=(20, 24, 20, 20))
        header.pack(fill="x")
        ttk.Label(header, text="🔗 LostLink", style="Sidebar.TLabel",
                  font=("Segoe UI", 16, "bold")).pack(anchor="w")
        ttk.Label(header, text="Lost & Found System", style="Sidebar.TLabel",
                  font=("Segoe UI", 8)).pack(anchor="w")

        menu_frame = ttk.Frame(sidebar, style="Sidebar.TFrame")
        menu_frame.pack(fill="x", pady=10)

        for page_name, label in self.MENU:
            btn = ttk.Button(
                menu_frame, text=label, style="Sidebar.TButton",
                command=lambda p=page_name: self.pilih_menu(p),
            )
            btn.pack(fill="x", padx=10, pady=2)
            self.sidebar_buttons[page_name] = btn

        ttk.Button(sidebar, text="↩  Logout", style="Sidebar.TButton",
                   command=self.logout).pack(fill="x", padx=10, pady=(30, 10), side="bottom")

        # ---------- Area konten ----------
        content_container = ttk.Frame(self, style="TFrame")
        content_container.grid(row=0, column=1, sticky="nsew")
        content_container.columnconfigure(0, weight=1)
        content_container.rowconfigure(0, weight=1)

        self.frames = {}
        for PageClass in (DashboardPage, LaporHilangPage, LaporDitemukanPage, PencarianPage, RiwayatPage):
            page_name = PageClass.__name__
            frame = PageClass(content_container, controller)
            self.frames[page_name] = frame
            frame.grid(row=0, column=0, sticky="nsew")

    def pilih_menu(self, page_name):
        self.tampilkan_page(page_name)

    def tampilkan_page(self, page_name):
        for name, btn in self.sidebar_buttons.items():
            btn.configure(style="SidebarActive.TButton" if name == page_name else "Sidebar.TButton")

        frame = self.frames[page_name]
        frame.tkraise()
        if hasattr(frame, "tampil"):
            frame.tampil()

    def logout(self):
        self.controller.current_user = None
        self.controller.tampilkan("LoginPage")
