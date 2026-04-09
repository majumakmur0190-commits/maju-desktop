import tkinter as tk
from tkinter import filedialog, messagebox, ttk
import pdfplumber
import pymysql
import requests
import re

API_PELANGGAN = "http://localhost:1987/maju/api/pelanggan.php"

# ========================
# KONEKSI MYSQL
# ========================
def koneksi_db():
    return pymysql.connect(
        host="localhost",
        user="root",
        password="",
        database="gudang"
    )

# ========================
# LOAD PELANGGAN
# ========================
def load_pelanggan():
    try:
        res = requests.get(API_PELANGGAN, timeout=5)
        res.raise_for_status()
        json_data = res.json()

        if json_data["status"] != "success":
            raise Exception("Response API tidak valid")

        return [p for p in json_data["data"] if p.get("aktif") == 1]

    except Exception as e:
        messagebox.showerror("API Error", str(e))
        return []

# ========================
# BACA PDF
# ========================
def baca_pdf(path):
    hasil = []

    with pdfplumber.open(path) as pdf:
        for page in pdf.pages:
            text = page.extract_text()
            if not text:
                continue

            for line in text.split("\n"):
                pola = r"^\d+\s+(\d+)\s+(.+?)\s+(\d+)\s+([\d,]+)\s+([\d,]+)$"
                match = re.match(pola, line)

                if match:
                    kode = match.group(1)
                    nama = match.group(2)
                    qty = int(match.group(3))
                    hpp = float(match.group(4).replace(",", ""))
                    total = float(match.group(5).replace(",", ""))

                    hasil.append((kode, nama, qty, hpp, total))

    return hasil

# ========================
# SIMPAN KE MYSQL
# ========================
def simpan_mysql(data_barang, pelanggan, no_order):
    conn = koneksi_db()
    cursor = conn.cursor()

    sql = """
    INSERT INTO pembelian
    (no_order, kode_barang, nama_barang, qty, hpp, total, pelanggan_id, nama_pelanggan)
    VALUES (%s, %s, %s, %s, %s, %s, %s, %s)
    """

    data_insert = []
    for d in data_barang:
        data_insert.append((
            no_order,
            d[0], d[1], d[2], d[3], d[4],
            pelanggan["pelanggan_id"],
            pelanggan["nama_pelanggan"]
        ))

    cursor.executemany(sql, data_insert)
    conn.commit()

    cursor.close()
    conn.close()

# ========================
# PILIH PDF
# ========================
def pilih_pdf():
    no_order = entry_order.get().strip()

    if not no_order:
        messagebox.showwarning("Validasi", "Nomor Order wajib diisi")
        return

    if not pelanggan_combo.get():
        messagebox.showwarning("Validasi", "Pilih pelanggan terlebih dahulu")
        return

    file_path = filedialog.askopenfilename(
        filetypes=[("PDF Files", "*.pdf")]
    )

    if not file_path:
        return

    try:
        data_barang = baca_pdf(file_path)

        if not data_barang:
            messagebox.showwarning("Info", "Data barang tidak ditemukan")
            return

        idx = pelanggan_combo.current()
        pelanggan = pelanggan_list[idx]

        simpan_mysql(data_barang, pelanggan, no_order)

        messagebox.showinfo(
            "Sukses",
            f"No Order : {no_order}\n"
            f"Pelanggan : {pelanggan['nama_pelanggan']}\n"
            f"Item      : {len(data_barang)} berhasil disimpan"
        )

        entry_order.delete(0, tk.END)

    except Exception as e:
        messagebox.showerror("Error", str(e))

# ========================
# UI TKINTER
# ========================
root = tk.Tk()
root.title("Import PDF Pembelian")
root.geometry("520x320")

tk.Label(
    root,
    text="Import Data Pembelian dari PDF",
    font=("Arial", 12, "bold")
).pack(pady=10)

# ===== NO ORDER =====
frame_order = tk.Frame(root)
frame_order.pack(pady=5)

tk.Label(frame_order, text="No Order", width=12, anchor="w").pack(side="left")

entry_order = tk.Entry(frame_order, width=45)
entry_order.pack(side="left")

# ===== PELANGGAN =====
frame_pelanggan = tk.Frame(root)
frame_pelanggan.pack(pady=10)

tk.Label(frame_pelanggan, text="Pelanggan", width=12, anchor="w").pack(side="left")

pelanggan_var = tk.StringVar()
pelanggan_combo = ttk.Combobox(
    frame_pelanggan,
    textvariable=pelanggan_var,
    state="readonly",
    width=42
)
pelanggan_combo.pack(side="left")

pelanggan_list = load_pelanggan()
pelanggan_combo["values"] = [p["nama_pelanggan"] for p in pelanggan_list]

# ===== BUTTON =====
tk.Button(
    root,
    text="Pilih PDF & Simpan ke MySQL",
    width=35,
    height=2,
    command=pilih_pdf
).pack(pady=25)

root.mainloop()
