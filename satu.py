import tkinter as tk
from tkinter import messagebox
from tkinter import ttk

# Mengimpor fungsi login dari file login.py
# Pastikan file ini berada di direktori yang sama dengan login.py
try:
    from belakang.login import login_user
    from belakang.config import load_config, save_config, test_connection, check_server_status
except ImportError:
    messagebox.showerror("Error", "File 'belakang/login.py' tidak ditemukan.")
    exit()

# Impor kelas DashboardApp dari file dashboard.py
try:
    from dashboard import DashboardApp
except ImportError:
    messagebox.showerror("Error", "File 'dashboard.py' tidak ditemukan.")
    exit()

class SettingsWindow(tk.Toplevel):
    """Jendela untuk mengatur konfigurasi aplikasi."""
    def __init__(self, parent):
        super().__init__(parent)
        self.title("Pengaturan Server")
        self.resizable(False, False)
        self.transient(parent) # Tetap di atas jendela utama
        self.grab_set() # Fokus hanya pada jendela ini
        self.center_window(400, 120)

        # Frame utama
        main_frame = ttk.Frame(self, padding="10")
        main_frame.pack(fill="both", expand=True)

        # Widget
        ttk.Label(main_frame, text="Alamat IP Server:").grid(row=0, column=0, sticky="w", padx=5, pady=5)
        
        self.ip_entry = ttk.Entry(main_frame, width=40)
        self.ip_entry.grid(row=0, column=1, sticky="ew", padx=5, pady=5)

        button_frame = ttk.Frame(main_frame)
        button_frame.grid(row=1, column=1, sticky="e", pady=10)

        test_button = ttk.Button(button_frame, text="Test Koneksi", command=self.run_test)
        test_button.pack(side="left", padx=(0, 5))
        save_button = ttk.Button(button_frame, text="Simpan", command=self.save_and_close, style="Accent.TButton")
        save_button.pack(side="left")

        # Muat konfigurasi saat ini
        self.load_current_config()

    def load_current_config(self):
        config = load_config()
        self.ip_entry.insert(0, config.get("server_ip", "localhost")) # Hanya satu baris ini yang diperlukan

    def save_and_close(self):
        """Menguji koneksi terlebih dahulu, lalu menyimpan jika berhasil atau jika pengguna memaksa."""
        new_ip = self.ip_entry.get()
        success, message = test_connection(new_ip)

        if success:
            if save_config({"server_ip": new_ip}):
                messagebox.showinfo("Sukses", "Koneksi berhasil dan pengaturan telah disimpan.\nHarap restart aplikasi.", parent=self)
            self.destroy()
        else:
            should_save = messagebox.askyesno("Koneksi Gagal", f"Gagal terhubung ke server:\n\n{message}\n\nApakah Anda tetap ingin menyimpan alamat ini?", parent=self)
            if should_save:
                if save_config({"server_ip": new_ip}):
                    messagebox.showwarning("Disimpan", "Pengaturan disimpan, namun koneksi gagal.\nHarap restart aplikasi.", parent=self)
                self.destroy()

    def run_test(self):
        """Menjalankan tes koneksi dan menampilkan hasilnya."""
        ip_to_test = self.ip_entry.get()
        success, message = test_connection(ip_to_test)
        if success:
            messagebox.showinfo("Sukses", message, parent=self)
        else:
            messagebox.showerror("Gagal", message, parent=self)
        
    def center_window(self, width, height):
        """Menempatkan jendela di tengah layar induknya."""
        # Memastikan update posisi relatif terhadap parent
        self.update_idletasks()
        parent_x = self.master.winfo_x()
        parent_y = self.master.winfo_y()
        parent_width = self.master.winfo_width()
        parent_height = self.master.winfo_height()
        self.geometry(f'{width}x{height}+{parent_x + (parent_width // 2) - (width // 2)}+{parent_y + (parent_height // 2) - (height // 2)}')

class LoginApp(tk.Tk):
    """
    Kelas untuk aplikasi login dengan antarmuka Tkinter.
    """
    def __init__(self):
        super().__init__()

        self.title("Login Aplikasi")
        self.resizable(False, False)

        # Konfigurasi grid
        self.grid_columnconfigure(1, weight=1)

        self.create_widgets()
        self.center_on_screen(350, 340)
        self.initial_server_check()

    def center_on_screen(self, width, height):
        """Menempatkan jendela utama di tengah layar."""
        # Memastikan ukuran jendela sudah di-render
        self.update_idletasks()
        screen_width = self.winfo_screenwidth()
        screen_height = self.winfo_screenheight()
        x = (screen_width // 2) - (width // 2)
        y = (screen_height // 2) - (height // 2)
        self.geometry(f'{width}x{height}+{x}+{y}')

    def create_widgets(self):
        """Membuat dan menempatkan widget di jendela."""
        # --- Logo Aplikasi ---
        # Catatan: tkinter hanya mendukung format GIF/PGM/PPM secara native.
        # Pastikan file 'logo.gif' ada di folder 'gambar'.
        try:
            # Muat gambar asli
            original_logo = tk.PhotoImage(file="gambar/logo.gif")
            # Perkecil gambar (subsample) agar sesuai. Angka 6 berarti ukurannya menjadi 1/6 dari aslinya.
            self.logo_image = original_logo.subsample(6, 6)
            
            # Atur ikon jendela
            self.iconphoto(True, self.logo_image)

            logo_label = ttk.Label(self, image=self.logo_image)
            logo_label.grid(row=0, column=0, columnspan=2, pady=(20, 10))
        except tk.TclError: # Error ini muncul jika file tidak ditemukan atau format tidak didukung
            # Jika file logo tidak ada, tampilkan teks sebagai gantinya
            ttk.Label(self, text="Logo Tidak Ditemukan", font=("Arial", 10)).grid(row=0, column=0, columnspan=2, pady=(20, 10))

        # Label dan Entry untuk Username
        tk.Label(self, text="Username:", font=("Arial", 10)).grid(row=1, column=0, padx=10, pady=10, sticky="w")
        self.username_entry = tk.Entry(self, font=("Arial", 10))
        self.username_entry.grid(row=1, column=1, padx=10, pady=10, sticky="ew")
        self.username_entry.focus() # Langsung fokus ke input username

        # Label dan Entry untuk Password
        tk.Label(self, text="Password:", font=("Arial", 10)).grid(row=2, column=0, padx=10, pady=10, sticky="w")
        self.password_entry = tk.Entry(self, show="*", font=("Arial", 10))
        self.password_entry.grid(row=2, column=1, padx=10, pady=10, sticky="ew")

        # Frame untuk tombol
        button_frame = ttk.Frame(self)
        button_frame.grid(row=3, column=0, columnspan=2, pady=15, padx=10, sticky="ew")
        button_frame.columnconfigure(0, weight=1)
        button_frame.columnconfigure(1, weight=1)

        # Tombol Login
        self.login_button = ttk.Button(button_frame, text="Login", command=self.attempt_login, style="Accent.TButton")
        self.login_button.grid(row=0, column=1, sticky="ew", padx=5)
        settings_button = ttk.Button(button_frame, text="Settings", command=self.open_settings)
        settings_button.grid(row=0, column=0, sticky="ew", padx=5)

    def attempt_login(self):
        """Mencoba untuk login menggunakan kredensial yang dimasukkan."""
        username = self.username_entry.get()
        password = self.password_entry.get()

        if not username or not password:
            messagebox.showwarning("Peringatan", "Username dan Password tidak boleh kosong!")
            return

        # Memanggil fungsi login_user dari file login.py
        # Fungsi ini akan mencetak status ke konsol
        response = login_user(username, password)

        if response:
            if response.get("status") == "success":
                user_data = response.get("data", {})
                # Sembunyikan jendela login
                self.withdraw()
                # Buka jendela dashboard
                DashboardApp(self, user_data)
            else:
                # Menampilkan pesan error dari API
                messagebox.showerror("Gagal Login", response.get("message", "Terjadi kesalahan."))
        else:
            # Pesan ini muncul jika ada masalah koneksi atau API tidak merespon dengan JSON
            messagebox.showerror("Error", "Tidak dapat terhubung ke server atau respon tidak valid.")

    def open_settings(self):
        """Membuka jendela pengaturan."""
        SettingsWindow(self)

    def initial_server_check(self):
        """Melakukan pengecekan server saat aplikasi dimulai."""
        success, message = check_server_status()
        if not success:
            messagebox.showwarning("Koneksi Server Gagal", 
                                   f"{message}\n\nForm login dinonaktifkan. Silakan periksa pengaturan server.")
            self.username_entry.config(state="disabled")
            self.password_entry.config(state="disabled")
            self.login_button.config(state="disabled")

if __name__ == "__main__":
    app = LoginApp()
    # Menambahkan style untuk tombol login
    style = ttk.Style(app)
    style.configure("Accent.TButton", foreground="white", background="#0078D7", font=("Arial", 10, "bold"))
    app.mainloop()
