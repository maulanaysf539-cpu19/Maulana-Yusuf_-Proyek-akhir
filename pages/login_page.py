import tkinter as tk
from tkinter import ttk, messagebox

import database
import style


class LoginPage(ttk.Frame):
    """Halaman login. Kredensial default: admin / admin123 (dibuat otomatis oleh database.init_db)."""

    def __init__(self, parent, controller):
        super().__init__(parent, style="TFrame")
        self.controller = controller

        card = ttk.Frame(self, style="Card.TFrame", padding=40)
        card.place(relx=0.5, rely=0.5, anchor="center", width=380, height=420)

        ttk.Label(card, text="🔗", style="Card.TLabel", font=("Segoe UI", 28)).pack(pady=(0, 4))
        ttk.Label(card, text="LostLink", style="Card.TLabel",
                  font=("Segoe UI", 20, "bold")).pack()
        ttk.Label(card, text="Sistem Informasi Lost & Found", style="Card.TLabel",
                  foreground=style.TEXT_MUTED).pack(pady=(0, 24))

        ttk.Label(card, text="Username", style="Card.TLabel").pack(anchor="w")
        self.entry_username = ttk.Entry(card, font=style.FONT_LABEL)
        self.entry_username.pack(fill="x", pady=(4, 14))

        ttk.Label(card, text="Password", style="Card.TLabel").pack(anchor="w")
        self.entry_password = ttk.Entry(card, font=style.FONT_LABEL, show="•")
        self.entry_password.pack(fill="x", pady=(4, 22))

        btn_login = ttk.Button(card, text="LOGIN", style="Primary.TButton", command=self.proses_login)
        btn_login.pack(fill="x", ipady=4)

        ttk.Label(card, text="Default: admin / admin123", style="Card.TLabel",
                  foreground=style.TEXT_MUTED, font=("Segoe UI", 8)).pack(pady=(16, 0))

        self.entry_username.bind("<Return>", lambda e: self.proses_login())
        self.entry_password.bind("<Return>", lambda e: self.proses_login())

    def tampil(self):
        """Dipanggil setiap kali halaman ini ditampilkan; reset field input."""
        self.entry_username.delete(0, tk.END)
        self.entry_password.delete(0, tk.END)
        self.entry_username.focus()

    def proses_login(self):
        username = self.entry_username.get().strip()
        password = self.entry_password.get().strip()

        if not username or not password:
            messagebox.showwarning("LostLink", "Username dan password wajib diisi.")
            return

        user = database.cek_login(username, password)
        if user:
            self.controller.current_user = user["nama_lengkap"] or user["username"]
            self.controller.tampilkan("DashboardPage")
        else:
            messagebox.showerror("LostLink", "Username atau password salah.")
