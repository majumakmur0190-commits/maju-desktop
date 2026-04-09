import requests
import json
from .config import get_api_url

def get_all_pelanggan():
    """Mengambil semua data pelanggan dari API."""
    api_url = get_api_url("pelanggan.php")
    try:
        response = requests.get(api_url, timeout=5)
        response.raise_for_status()
        return response.json()
    except requests.exceptions.RequestException as e:
        return {"status": "error", "message": f"Gagal terhubung ke server: {e}"}
    except json.JSONDecodeError:
        return {"status": "error", "message": "Gagal mem-parsing respons dari server."}

def add_pelanggan(data):
    """Menambah data pelanggan baru via API."""
    api_url = get_api_url("pelanggan.php")
    headers = {"Content-Type": "application/json"}
    try:
        response = requests.post(api_url, data=json.dumps(data), headers=headers, timeout=5)
        response.raise_for_status()
        return response.json()
    except requests.exceptions.RequestException as e:
        return {"status": "error", "message": f"Gagal menambah pelanggan: {e}"}

def update_pelanggan(pelanggan_id, data):
    """Memperbarui data pelanggan via API."""
    api_url = f"{get_api_url('pelanggan.php')}?id={pelanggan_id}"
    headers = {"Content-Type": "application/json"}
    try:
        response = requests.put(api_url, data=json.dumps(data), headers=headers, timeout=5)
        response.raise_for_status()
        return response.json()
    except requests.exceptions.RequestException as e:
        return {"status": "error", "message": f"Gagal memperbarui pelanggan: {e}"}

def delete_pelanggan(pelanggan_id):
    """Menghapus data pelanggan via API (soft delete)."""
    api_url = f"{get_api_url('pelanggan.php')}?id={pelanggan_id}"
    try:
        response = requests.delete(api_url, timeout=5)
        response.raise_for_status()
        return response.json()
    except requests.exceptions.RequestException as e:
        return {"status": "error", "message": f"Gagal menghapus pelanggan: {e}"}
