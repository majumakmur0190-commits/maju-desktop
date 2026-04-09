import tkinter as tk
from tkinter import ttk

# Impor halaman-halaman yang sudah dibuat
from penjualan import PenjualanPage
from transaksi import TransaksiPage
from barang import Barangpage
from pelanggan import PelangganPage
from kategori import KategoriPage
from profil import Profilpage

class DashboardApp(tk.Toplevel):
    """
    Kelas untuk jendela Dashboard utama yang muncul setelah login.
    Jendela ini menggunakan Toplevel untuk berjalan di atas jendela login.
    """
    def __init__(self, parent, user_data):
        super().__init__(parent)
        self.parent = parent
        self.user_data = user_data

        username = self.user_data.get('username', 'User')
        self.title(f"Dashboard - Selamat Datang, {username}")
        self.geometry("800x600")

        # Menangani event penutupan jendela dashboard
        self.protocol("WM_DELETE_WINDOW", self.on_closing)

        self.configure_styles()
        self.create_tabs()

    def configure_styles(self):
        """Mendefinisikan style kustom untuk widget ttk."""
        style = ttk.Style(self)

        # Konfigurasi untuk tab
        style.configure('TNotebook.Tab',
                        font=('Arial', 8, 'bold'),
                        padding=[1,1 ],         # Padding kiri/kanan dan atas/bawah
                        foreground='grey')

        # Mengubah warna saat tab dipilih (aktif)
        style.map('TNotebook.Tab',
                  foreground=[('selected', '#0078D7')],  # Warna teks biru saat aktif
                  background=[('selected', '#FFFFFF'), ('!selected', '#F0F0F0')]) # Warna latar belakang

    def create_tabs(self):
        # Membuat Notebook (antarmuka tab)
        tab_control = ttk.Notebook(self)

        # Membuat instance dari setiap halaman
        penjualan_tab = PenjualanPage(tab_control)
        transaksi_tab = TransaksiPage(tab_control)
        barang_tab = Barangpage(tab_control)
        pelanggan_tab = PelangganPage(tab_control)
        kategori_tab = KategoriPage(tab_control)
        profil_tab = Profilpage(tab_control)



        # Menambahkan tab ke Notebook
        tab_control.add(penjualan_tab, text='Daftar Penjualan')
        tab_control.add(transaksi_tab, text='Buat Transaksi Baru')
        tab_control.add(barang_tab, text='Daftar Barang')
        tab_control.add(pelanggan_tab, text='Daftar Pelanggan')
        tab_control.add(kategori_tab, text='Daftar Kategori')
        tab_control.add(profil_tab, text='Profil')


        # Menampilkan notebook
        tab_control.pack(expand=1, fill="both")

    def on_closing(self):
        # Saat jendela dashboard ditutup, tutup juga aplikasi utamanya (jendela login).
        self.parent.destroy()
