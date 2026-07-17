"""
main.py
Entry point aplikasi LostLink.

Cara menjalankan:
    python main.py

Login default (dibuat otomatis saat pertama kali dijalankan):
    username : admin
    password : admin123
"""

import tkinter as tk
from tkinter import ttk

import database
import style
from pages.login_page import LoginPage
from pages.main_layout import MainLayout


class App(tk.Tk):
    def __init__(self):
        super().__init__()
        self.title("LostLink - Sistem Informasi Lost & Found")
        self.geometry("1100x680")
        self.minsize(950, 600)
        self.configure(bg=style.BG)

        setup = style.setup_style(self)

        self.current_user = None

        container = ttk.Frame(self, style="TFrame")
        container.pack(fill="both", expand=True)
        container.columnconfigure(0, weight=1)
        container.rowconfigure(0, weight=1)

        self.login_page = LoginPage(container, self)
        self.login_page.grid(row=0, column=0, sticky="nsew")

        self.main_layout = MainLayout(container, self)
        self.main_layout.grid(row=0, column=0, sticky="nsew")

        self.tampilkan("LoginPage")

    def tampilkan(self, page_name):
        """Berpindah antara halaman Login dan tampilan utama (sidebar + konten)."""
        if page_name == "LoginPage":
            self.login_page.tkraise()
            self.login_page.tampil()
        else:
            self.main_layout.tkraise()
            self.main_layout.tampilkan_page(page_name)


if __name__ == "__main__":
    database.init_db()
    app = App()
    app.mainloop()
