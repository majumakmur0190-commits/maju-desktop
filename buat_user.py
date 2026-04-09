import requests
import json

# URL dari API endpoint untuk users
API_URL = "http://localhost/maju/api/users.php"

def create_user(username, password, nama, role="kasir"):
    """
    Mengirim permintaan POST untuk membuat user baru ke API.

    Args:
        username (str): Username untuk user baru.
        password (str): Password untuk user baru.
        nama (str): Nama lengkap user baru.
        role (str, optional): Role user. Defaultnya adalah "kasir".

    Returns:
        dict: Respon JSON dari API, atau None jika terjadi error.
    """
    # Data yang akan dikirim dalam body request
    user_data = {
        "username": username,
        "password": password,
        "nama": nama,
        "role": role
    }

    # Header untuk menandakan kita mengirim data JSON
    headers = {
        "Content-Type": "application/json"
    }

    print(f"[*] Mencoba membuat user: {username}...")

    try:
        # Mengirim permintaan POST
        # Menggunakan json.dumps untuk mengubah dictionary Python menjadi string JSON
        response = requests.post(API_URL, data=json.dumps(user_data), headers=headers)

        # Memeriksa apakah request berhasil (status code 2xx)
        response.raise_for_status()

        # Mengembalikan respon dalam format dictionary
        print(f"[+] Respon dari server (Status: {response.status_code}):")
        return response.json()

    except requests.exceptions.HTTPError as http_err:
        # Menangani error HTTP (misal: 400, 404, 500)
        print(f"[!] HTTP error terjadi: {http_err}")
        print(f"    Respon: {response.text}")
    except requests.exceptions.RequestException as err:
        # Menangani error koneksi atau lainnya
        print(f"[!] Error koneksi: {err}")
    
    return None

# ===================================================
# 🔹 CONTOH PENGGUNAAN
# ===================================================
if __name__ == "__main__":
    # Ganti nilai di bawah ini dengan data user yang ingin Anda buat
    new_user_response = create_user("python", "123456", "python", "admin")

    if new_user_response:
        print(json.dumps(new_user_response, indent=2))
