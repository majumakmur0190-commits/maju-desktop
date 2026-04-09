import tkinter as tk
from tkinter import ttk

class TransaksiPage(ttk.Frame):
    """
    Kelas untuk Frame yang berisi UI Halaman Pembuatan Transaksi.
    """
    def __init__(self, parent):
        super().__init__(parent)

        # Konten untuk halaman transaksi
        label = ttk.Label(self, text="Halaman Buat Transaksi Baru", font=("Arial", 20, "bold"))
        label.pack(padx=20, pady=50)

        # Di sini nanti bisa ditambahkan form (Label, Entry, Button)
        # untuk menginput data transaksi baru.
