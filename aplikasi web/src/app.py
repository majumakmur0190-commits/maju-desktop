import tkinter as tk
from tkinter import ttk, messagebox
import webview
import json
import os, sys
import urllib.request
import urllib.error
import threading

CONFIG_FILE = "config.json"

def resource_path(relative_path):
    """ Mendapatkan path absolut ke resource, berfungsi untuk dev dan PyInstaller """
    try:
        # PyInstaller membuat folder temp dan menyimpan path di _MEIPASS
        base_path = sys._MEIPASS
    except Exception:
        base_path = os.path.abspath(".")

    return os.path.join(base_path, relative_path)

def load_config():
    if os.path.exists(resource_path("logo.ico")):
        icon = resource_path("logo.ico")
    elif os.path.exists(resource_path("logo.png")):
        icon = resource_path("logo.png")
    else:
        icon = None
    return {
        "server_url": "http://localhost:1987/maju",
        "icon_path": icon
    }

def save_config(data):
    with open(CONFIG_FILE, "w") as f:
        json.dump(data, f)

# =================== API UNTUK SINKRONISASI =====================
class SyncAPI:
    def __init__(self, app):
        self.app = app

    # Dipanggil dari JS saat URL diubah di WebView
    def url_changed(self, new_url):
        self.app.update_url_from_webview(new_url)

# =========================== Aplikasi ============================
class WebApp:
    def __init__(self, root):
        self.root = root
        self.root.title("Pengaturan Aplikasi Majumakmur")
        self.root.geometry("300x150")
        self.root.resizable(False, False)

        self.config = load_config()

        # Set icon Tkinter jika ada
        if self.config["icon_path"]:
            try:
                if self.config["icon_path"].endswith(".ico"):
                    self.root.iconbitmap(self.config["icon_path"])
                else:  # .png
                    self.tk_icon = tk.PhotoImage(file=self.config["icon_path"])
                    self.root.iconphoto(True, self.tk_icon)
            except Exception as e:
                print("Gagal memuat ikon:", e)

        self.webview_window = None

        ttk.Label(root, text="Aplikasi majumakmur").pack(pady=10)
        ttk.Button(root, text="Buka Aplikasi", command=self.open_webview).pack(pady=5)
        ttk.Button(root, text="Pengaturan", command=self.open_settings).pack(pady=5)

    # ---------------- Sinkronisasi -------------------------
    def update_url_from_webview(self, new_url):
        if hasattr(self, "settings_window") and self.settings_window.winfo_exists():
            self.url_entry.delete(0, tk.END)
            self.url_entry.insert(0, new_url)
        self.config["server_url"] = new_url
        save_config(self.config)

    # ---------------- Buka WebView -------------------------
    def open_webview(self):
        if self.webview_window:
            return  # sudah terbuka

        url = self.config.get("server_url", "http://localhost:1987/maju")
        api = SyncAPI(self)

        self.webview_window = webview.create_window(
            title="Majumakmur",
            url=url,
            width=1024,
            height=768,
            js_api=api
        )

        # Listener JS untuk menangkap perubahan URL
        def on_loaded():
            script = """
                window.addEventListener('hashchange', () => window.pywebview.api.url_changed(window.location.href));
                window.addEventListener('popstate', () => window.pywebview.api.url_changed(window.location.href));
            """
            self.webview_window.evaluate_js(script)

        webview.start(func=on_loaded)

    # ---------------- Pengaturan ---------------------------
    def open_settings(self):
        if hasattr(self, "settings_window") and self.settings_window.winfo_exists():
            self.settings_window.lift()
            return

        self.settings_window = tk.Toplevel(self.root)
        self.settings_window.title("Pengaturan Server")
        self.settings_window.geometry("450x180")
        self.settings_window.transient(self.root)
        self.settings_window.grab_set()  # modal

        ttk.Label(self.settings_window, text="URL Server:").pack(pady=10)
        self.url_entry = ttk.Entry(self.settings_window, width=50)
        self.url_entry.pack(padx=10, fill='x')
        self.url_entry.insert(0, self.config.get("server_url", ""))

        def save_settings():
            new_url = self.url_entry.get().strip()
            if not new_url.startswith("http://") and not new_url.startswith("https://"):
                messagebox.showerror("Error", "URL harus diawali http:// atau https://", parent=self.settings_window)
                return
            self.config["server_url"] = new_url
            save_config(self.config)
            messagebox.showinfo("Berhasil", "Pengaturan disimpan ✔", parent=self.settings_window)
            if self.webview_window:
                self.webview_window.load_url(new_url)

        def test_connection():
            url_to_test = self.url_entry.get().strip()
            if not url_to_test.startswith("http://") and not url_to_test.startswith("https://"):
                messagebox.showerror("Error", "URL harus diawali http:// atau https://", parent=self.settings_window)
                return

            # Menonaktifkan tombol selama pengujian
            for child in frame.winfo_children():
                child.config(state="disabled")
            self.settings_window.update_idletasks()

            def run_test():
                try:
                    # Timeout 5 detik untuk menghindari menunggu terlalu lama
                    response = urllib.request.urlopen(url_to_test, timeout=5)
                    if 200 <= response.getcode() < 300:
                        messagebox.showinfo("Berhasil", f"Koneksi ke server berhasil!", parent=self.settings_window)
                    else:
                        messagebox.showwarning("Gagal", f"Server merespon dengan status: {response.getcode()}", parent=self.settings_window)
                except urllib.error.URLError as e:
                    messagebox.showerror("Error", f"Gagal terhubung ke server: {e.reason}", parent=self.settings_window)
                except Exception as e:
                    messagebox.showerror("Error", f"Terjadi kesalahan tak terduga: {e}", parent=self.settings_window)
                finally:
                    # Mengaktifkan kembali tombol setelah selesai
                    for child in frame.winfo_children():
                        child.config(state="normal")

            # Menjalankan tes di thread terpisah agar GUI tidak freeze
            threading.Thread(target=run_test, daemon=True).start()

        frame = ttk.Frame(self.settings_window)
        frame.pack(pady=15)
        ttk.Button(frame, text="Test Koneksi", command=test_connection).pack(side='left', padx=5)
        ttk.Button(frame, text="Simpan", command=save_settings).pack(side='left', padx=5)
        ttk.Button(frame, text="Tutup", command=self.settings_window.destroy).pack(side='left', padx=5)

# ========================= MAIN ============================
def main():
    root = tk.Tk()
    app = WebApp(root)
    root.mainloop()

if __name__ == "__main__":
    main()
