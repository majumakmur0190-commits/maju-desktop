import tkinter as tk
from tkinter import ttk

class PenjualanPage(ttk.Frame):
    """
    Kelas untuk Frame yang berisi UI Halaman Penjualan.
    """
    def __init__(self, parent):
        super().__init__(parent)

        # Konten untuk halaman penjualan
        label = ttk.Label(self, text="Halaman Daftar Penjualan", font=("Arial", 20, "bold"))
        label.pack(padx=20, pady=50)

        # Di sini nanti bisa ditambahkan tabel (Treeview) untuk menampilkan data penjualan
        # dan tombol untuk refresh data.
