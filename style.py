"""
style.py
Konstanta warna dan konfigurasi ttk.Style supaya tampilan seluruh aplikasi
konsisten dan mendekati desain mockup (tema biru).
"""

from tkinter import ttk

# Palet warna utama
PRIMARY = "#1E4FD8"       # biru utama (sidebar, tombol utama)
PRIMARY_DARK = "#153A9E"
BG = "#F4F6FB"            # latar konten
CARD_BG = "#FFFFFF"
TEXT_DARK = "#1B1F3B"
TEXT_MUTED = "#6B7280"

RED_BG = "#FDE7E7"
RED_TEXT = "#D64545"
GREEN_BG = "#E4F6EA"
GREEN_TEXT = "#2E9E5B"
BLUE_BG = "#E7EEFD"
BLUE_TEXT = "#1E4FD8"
AMBER_BG = "#FDF3DC"
AMBER_TEXT = "#C98A12"

FONT_TITLE = ("Segoe UI", 20, "bold")
FONT_SUBTITLE = ("Segoe UI", 10)
FONT_LABEL = ("Segoe UI", 10)
FONT_BOLD = ("Segoe UI", 11, "bold")
FONT_BUTTON = ("Segoe UI", 10, "bold")


def setup_style(root):
    style = ttk.Style(root)
    try:
        style.theme_use("clam")
    except Exception:
        pass

    style.configure("TFrame", background=BG)
    style.configure("Card.TFrame", background=CARD_BG)
    style.configure("Sidebar.TFrame", background=PRIMARY)

    style.configure("TLabel", background=BG, foreground=TEXT_DARK, font=FONT_LABEL)
    style.configure("Card.TLabel", background=CARD_BG, foreground=TEXT_DARK, font=FONT_LABEL)
    style.configure("Title.TLabel", background=BG, foreground=TEXT_DARK, font=FONT_TITLE)
    style.configure("Muted.TLabel", background=BG, foreground=TEXT_MUTED, font=FONT_SUBTITLE)
    style.configure("Sidebar.TLabel", background=PRIMARY, foreground="white", font=FONT_BOLD)

    style.configure(
        "Primary.TButton",
        background=PRIMARY,
        foreground="white",
        font=FONT_BUTTON,
        padding=8,
        borderwidth=0,
    )
    style.map("Primary.TButton", background=[("active", PRIMARY_DARK)])

    style.configure(
        "Sidebar.TButton",
        background=PRIMARY,
        foreground="white",
        font=FONT_LABEL,
        padding=10,
        borderwidth=0,
        anchor="w",
    )
    style.map("Sidebar.TButton", background=[("active", PRIMARY_DARK)])

    style.configure(
        "SidebarActive.TButton",
        background=PRIMARY_DARK,
        foreground="white",
        font=FONT_BOLD,
        padding=10,
        borderwidth=0,
        anchor="w",
    )

    style.configure("Treeview", rowheight=26, font=FONT_LABEL, background="white", fieldbackground="white")
    style.configure("Treeview.Heading", font=FONT_BOLD)

    return style
