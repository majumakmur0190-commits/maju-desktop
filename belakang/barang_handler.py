import requests
import json
from .config import get_api_url

def get_all_barang():
    """Mengambil semua data barang dari API."""
    api_url = get_api_url("barang.php")
    try:
        response = requests.get(api_url, timeout=5)
        response.raise_for_status()
        return response.json()
    except requests.exceptions.RequestException as e:
        return {"status": "error", "message": f"Gagal terhubung ke server: {e}"}
    except json.JSONDecodeError:
        return {"status": "error", "message": "Gagal mem-parsing respons dari server."}

def get_all_kategori():
    """Mengambil semua data kategori dari API."""
    api_url = get_api_url("kategori.php") # Asumsi endpoint kategori.php ada
    try:
        response = requests.get(api_url, timeout=5)
        response.raise_for_status()
        return response.json()
    except requests.exceptions.RequestException:
        return {"status": "error", "data": []} # Kembalikan list kosong jika gagal

def add_barang(data):
    """Menambah data barang baru via API."""
    api_url = get_api_url("barang.php")
    headers = {"Content-Type": "application/json"}
    try:
        response = requests.post(api_url, data=json.dumps(data), headers=headers, timeout=5)
        response.raise_for_status()
        return response.json()
    except requests.exceptions.RequestException as e:
        return {"status": "error", "message": f"Gagal menambah barang: {e}"}

def update_barang(barang_id, data):
    """Memperbarui data barang via API."""
    api_url = f"{get_api_url('barang.php')}?id={barang_id}"
    headers = {"Content-Type": "application/json"}
    try:
        response = requests.put(api_url, data=json.dumps(data), headers=headers, timeout=5)
        response.raise_for_status()
        return response.json()
    except requests.exceptions.RequestException as e:
        return {"status": "error", "message": f"Gagal memperbarui barang: {e}"}

def delete_barang(barang_id):
    """Menghapus data barang via API (soft delete)."""
    api_url = f"{get_api_url('barang.php')}?id={barang_id}"
    try:
        response = requests.delete(api_url, timeout=5)
        response.raise_for_status()
        return response.json()
    except requests.exceptions.RequestException as e:
        return {"status": "error", "message": f"Gagal menghapus barang: {e}"}
