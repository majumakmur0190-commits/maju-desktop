import requests
import json
from .config import get_api_url

# URL dari API endpoint untuk login
API_URL = get_api_url("login.php")

def login_user(username, password):
    """
    Mengirim permintaan POST untuk login user ke API.

    Args:
        username (str): Username yang akan digunakan untuk login.
        password (str): Password yang akan digunakan untuk login.

    Returns:
        dict: Respon JSON dari API, atau None jika terjadi error.
    """
    # Data yang akan dikirim dalam body request
    login_credentials = {
        "username": username,
        "password": password
    }

    # Header untuk menandakan kita mengirim data JSON
    headers = {
        "Content-Type": "application/json"
    }

    print(f"[*] Mencoba login sebagai: {username}...")

    try:
        # Mengirim permintaan POST dengan data login
        response = requests.post(API_URL, data=json.dumps(login_credentials), headers=headers)

        # Tidak perlu raise_for_status() karena API login
        # selalu mengembalikan status 200 OK bahkan untuk login gagal.
        # Kita akan cek status dari body JSON.

        print(f"[+] Respon dari server (Status HTTP: {response.status_code}):")
        return response.json()

    except requests.exceptions.RequestException as err:
        # Menangani error koneksi atau lainnya
        print(f"[!] Error koneksi: {err}")
    except json.JSONDecodeError:
        # Menangani jika respon dari server bukan JSON yang valid
        print(f"[!] Gagal mem-parsing respon JSON dari server.")
        print(f"    Respon mentah: {response.text}")
    
    return None

# ===================================================
# 🔹 CONTOH PENGGUNAAN
# ===================================================
if __name__ == "__main__":

    if login_response:
        print(json.dumps(login_response, indent=2))
