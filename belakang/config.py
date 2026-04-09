import json
import os
import requests

CONFIG_FILE = "config.json"

def get_default_config():
    """Mengembalikan konfigurasi default."""
    return {"server_ip": "localhost"}

def load_config():
    """
    Memuat konfigurasi dari file config.json.
    Jika file tidak ada, buat dengan nilai default.
    """
    if not os.path.exists(CONFIG_FILE):
        save_config(get_default_config())
        return get_default_config()
    
    try:
        with open(CONFIG_FILE, 'r') as f:
            return json.load(f)
    except (json.JSONDecodeError, IOError):
        # Jika file rusak atau tidak bisa dibaca, kembalikan default
        return get_default_config()

def save_config(config_data):
    """Menyimpan data konfigurasi ke file config.json."""
    try:
        with open(CONFIG_FILE, 'w') as f:
            json.dump(config_data, f, indent=4)
        return True
    except IOError:
        return False

def get_api_url(endpoint):
    """Membangun URL API lengkap berdasarkan IP server dan endpoint."""
    config = load_config()
    server_ip = config.get("server_ip", "localhost")
    return f"http://{server_ip}/maju/api/{endpoint}"

def test_connection(server_ip):
    """
    Menguji koneksi ke endpoint test.php dengan alamat IP yang diberikan.

    Args:
        server_ip (str): Alamat IP server yang akan diuji, contoh: "192.168.1.10".

    Returns:
        tuple: (bool, str) -> (sukses/gagal, pesan_status)
    """
    if not server_ip:
        return False, "Alamat IP tidak boleh kosong."

    test_url = f"http://{server_ip}/maju/api/test.php"
    try:
        # Mengirim request POST dengan timeout 5 detik
        response = requests.post(test_url, timeout=5)

        # Coba parse JSON, jika gagal, koneksi tetap dianggap gagal
        data = response.json()
        if response.status_code == 200 and data.get("status") == "success":
            return True, data.get("message", "Koneksi berhasil!")
        return False, "Gagal terhubung. Pastikan alamat server benar."
    except (requests.exceptions.RequestException, json.JSONDecodeError):
        # Menangani semua jenis error koneksi atau parsing JSON
        return False, "Gagal tersambung ke server. Periksa alamat dan koneksi internet Anda."

def check_server_status():
    """
    Memeriksa status server menggunakan konfigurasi yang tersimpan.
    
    Returns:
        tuple: (bool, str) -> (sukses/gagal, pesan_status)
    """
    config = load_config()
    server_ip = config.get("server_ip", "localhost")
    return test_connection(server_ip)
