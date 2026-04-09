import requests
import json
from .config import get_api_url

def get_all_kategori():
    """Mengambil semua data kategori dari API."""
    api_url = get_api_url("kategori.php")
    try:
        response = requests.get(api_url, timeout=5)
        response.raise_for_status()
        return response.json()
    except requests.exceptions.RequestException as e:
        return {"status": "error", "message": f"Gagal terhubung ke server: {e}", "data": []}
    except json.JSONDecodeError:
        return {"status": "error", "message": "Gagal mem-parsing respons dari server.", "data": []}

def add_kategori(data):
    """Menambah data kategori baru via API."""
    api_url = get_api_url("kategori.php")
    headers = {"Content-Type": "application/json"}
    try:
        response = requests.post(api_url, data=json.dumps(data), headers=headers, timeout=5)
        response.raise_for_status()
        return response.json()
    except requests.exceptions.RequestException as e:
        return {"status": "error", "message": f"Gagal menambah kategori: {e}"}

def update_kategori(kategori_id, data):
    """Memperbarui data kategori via API."""
    api_url = f"{get_api_url('kategori.php')}?id={kategori_id}"
    headers = {"Content-Type": "application/json"}
    try:
        response = requests.put(api_url, data=json.dumps(data), headers=headers, timeout=5)
        response.raise_for_status()
        return response.json()
    except requests.exceptions.RequestException as e:
        return {"status": "error", "message": f"Gagal memperbarui kategori: {e}"}

def delete_kategori(kategori_id):
    """Menghapus data kategori via API (soft delete)."""
    api_url = f"{get_api_url('kategori.php')}?id={kategori_id}"
    try:
        response = requests.delete(api_url, timeout=5)
        response.raise_for_status()
        return response.json()
    except requests.exceptions.RequestException as e:
        return {"status": "error", "message": f"Gagal menghapus kategori: {e}"}
