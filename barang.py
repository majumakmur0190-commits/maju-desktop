import tkinter as tk
from tkinter import ttk, messagebox
from belakang import barang_handler

class BarangForm(tk.Toplevel):
    """Jendela untuk menambah atau mengedit data barang."""
    def __init__(self, parent, item_data=None, kategori_list=None):
        super().__init__(parent)
        self.parent = parent
        self.item_data = item_data
        self.kategori_list = kategori_list if kategori_list else []
        self.kategori_map = {k['nama_kategori']: k['kategori_id'] for k in self.kategori_list}

        self.title("Edit Barang" if item_data else "Tambah Barang")
        self.geometry("400x350")
        self.resizable(False, False)
        self.transient(parent)
        self.grab_set()

        self.create_widgets()
        if self.item_data:
            self.load_data()

    def create_widgets(self):
        frame = ttk.Frame(self, padding="10")
        frame.pack(fill="both", expand=True)

        fields = ["Nama Barang", "Kategori", "Harga HNA", "Diskon Beli (%)", "Diskon Jual (%)", "Stok", "Satuan"]
        self.entries = {}

        for i, field in enumerate(fields):
            ttk.Label(frame, text=f"{field}:").grid(row=i, column=0, sticky="w", padx=5, pady=5)
            if field == "Kategori":
                kategori_names = list(self.kategori_map.keys())
                self.entries[field] = ttk.Combobox(frame, values=kategori_names, state="readonly")
            else:
                self.entries[field] = ttk.Entry(frame)
            self.entries[field].grid(row=i, column=1, sticky="ew", padx=5, pady=5)

        frame.columnconfigure(1, weight=1)

        save_button = ttk.Button(frame, text="Simpan", command=self.save, style="Accent.TButton")
        save_button.grid(row=len(fields), column=1, sticky="e", padx=5, pady=15)

    def load_data(self):
        self.entries["Nama Barang"].insert(0, self.item_data.get("nama_barang", ""))
        
        # Set combobox value
        kategori_id = self.item_data.get("kategori_id")
        for nama, id_ in self.kategori_map.items():
            if id_ == kategori_id:
                self.entries["Kategori"].set(nama)
                break

        self.entries["Harga HNA"].insert(0, self.item_data.get("harga_hna", "0.0"))
        self.entries["Diskon Beli (%)"].insert(0, self.item_data.get("diskon_beli", "0.0"))
        self.entries["Diskon Jual (%)"].insert(0, self.item_data.get("diskon_jual", "0.0"))
        self.entries["Stok"].insert(0, self.item_data.get("stok", "0"))
        self.entries["Satuan"].insert(0, self.item_data.get("satuan", ""))

    def save(self):
        try:
            nama_kategori = self.entries["Kategori"].get()
            if not nama_kategori:
                messagebox.showerror("Error", "Kategori wajib dipilih.", parent=self)
                return

            data = {
                "nama_barang": self.entries["Nama Barang"].get(),
                "kategori_id": self.kategori_map[nama_kategori],
                "harga_hna": float(self.entries["Harga HNA"].get()),
                "diskon_beli": float(self.entries["Diskon Beli (%)"].get()),
                "diskon_jual": float(self.entries["Diskon Jual (%)"].get()),
                "stok": int(self.entries["Stok"].get()),
                "satuan": self.entries["Satuan"].get(),
            }

            if not data["nama_barang"]:
                messagebox.showerror("Error", "Nama barang tidak boleh kosong.", parent=self)
                return

            if self.item_data: # Update
                response = barang_handler.update_barang(self.item_data["barang_id"], data)
            else: # Create
                response = barang_handler.add_barang(data)

            if response.get("status") == "success":
                messagebox.showinfo("Sukses", response.get("message"), parent=self.parent)
                self.parent.sync_data()
                self.destroy()
            else:
                messagebox.showerror("Gagal", response.get("message", "Terjadi kesalahan."), parent=self)

        except ValueError:
            messagebox.showerror("Error", "Pastikan Harga, Diskon, dan Stok adalah angka yang valid.", parent=self)
        except Exception as e:
            messagebox.showerror("Error", f"Terjadi kesalahan: {e}", parent=self)

class Barangpage(ttk.Frame):
    """
    Kelas untuk Frame yang berisi UI Halaman Manajemen Barang.
    """
    def __init__(self, parent):
        super().__init__(parent)
        self.local_barang_data = []
        self.kategori_list = []
        self.filtered_data = []
        self.items_per_page = 34
        self.current_page = 1

        self.create_widgets()
        self.sync_data()

    def create_widgets(self):
        # Frame Atas: Pencarian dan Tombol
        top_frame = ttk.Frame(self, padding="1")
        top_frame.pack(fill="x")

        ttk.Label(top_frame, text="Cari Barang:").pack(side="left", padx=(0, 5))
        self.search_var = tk.StringVar()
        self.search_var.trace_add("write", lambda *args: self.filter_table())
        search_entry = ttk.Entry(top_frame, textvariable=self.search_var, width=30)
        search_entry.pack(side="left", fill="x", expand=True)

        button_frame = ttk.Frame(top_frame)
        button_frame.pack(side="right")

        ttk.Button(button_frame, text="Tambah", command=self.open_add_form).pack(side="left", padx=5)
        self.edit_button = ttk.Button(button_frame, text="Edit", command=self.open_edit_form, state="disabled")
        self.edit_button.pack(side="left", padx=5)
        self.delete_button = ttk.Button(button_frame, text="Hapus", command=self.delete_item, state="disabled")
        self.delete_button.pack(side="left", padx=5)
        ttk.Button(button_frame, text="Refresh", command=self.sync_data).pack(side="left", padx=5)

        # Tabel (Treeview)
        tree_frame = ttk.Frame(self, padding="1")
        tree_frame.pack(fill="both", expand=True)

        columns = ("id", "nama", "kategori", "harga", "stok", "satuan")
        self.tree = ttk.Treeview(tree_frame, columns=columns, show="headings")

        self.tree.heading("id", text="ID")
        self.tree.heading("nama", text="Nama Barang")
        self.tree.heading("kategori", text="Kategori")
        self.tree.heading("harga", text="Harga HNA")
        self.tree.heading("stok", text="Stok")
        self.tree.heading("satuan", text="Satuan")

        self.tree.column("id", width=50, anchor="center")
        self.tree.column("nama", width=650)
        self.tree.column("kategori", width=50)
        self.tree.column("harga", width=50, anchor="e") # 'e' untuk rata kanan (east)
        self.tree.column("stok", width=50, anchor="center")
        self.tree.column("satuan", width=50, anchor="center")

        self.tree.pack(side="left", fill="both", expand=True)

        scrollbar = ttk.Scrollbar(tree_frame, orient="vertical", command=self.tree.yview)
        self.tree.configure(yscrollcommand=scrollbar.set)
        scrollbar.pack(side="right", fill="y")

        self.tree.bind("<<TreeviewSelect>>", self.on_item_select)

        # Frame Bawah: Paginasi
        pagination_frame = ttk.Frame(self, padding="10")
        pagination_frame.pack(fill="x")

        self.prev_button = ttk.Button(pagination_frame, text="<< Sebelumnya", command=self.prev_page)
        self.prev_button.pack(side="left")

        self.page_label = ttk.Label(pagination_frame, text="Halaman 1 / 1")
        self.page_label.pack(side="left", fill="x", expand=True)

        self.next_button = ttk.Button(pagination_frame, text="Berikutnya >>", command=self.next_page)
        self.next_button.pack(side="right")

    def sync_data(self):
        # Sync Kategori
        kategori_response = barang_handler.get_all_kategori()
        if kategori_response.get("status") == "success":
            self.kategori_list = kategori_response.get("data", [])
        else:
            self.kategori_list = []
            messagebox.showwarning("Peringatan", "Gagal memuat data kategori. Fungsi tambah/edit mungkin terbatas.")

        # Sync Barang
        response = barang_handler.get_all_barang()
        if response.get("status") == "success":
            self.local_barang_data = response.get("data", [])
            self.filter_table()
        else:
            messagebox.showerror("Gagal Sinkronisasi", response.get("message", "Tidak dapat memuat data barang."))

    def populate_table(self, data):
        # Hitung paginasi
        self.total_pages = (len(data) + self.items_per_page - 1) // self.items_per_page
        self.total_pages = max(self.total_pages, 1) # Minimal 1 halaman

        start_index = (self.current_page - 1) * self.items_per_page
        end_index = start_index + self.items_per_page
        paginated_data = data[start_index:end_index]

        # Hapus data lama
        for item in self.tree.get_children():
            self.tree.delete(item)

        # Masukkan data baru
        for item in paginated_data:
            values = (
                item.get("barang_id"),
                item.get("nama_barang"),
                item.get("nama_kategori"),
                f"Rp {item.get('harga_hna', 0):,.2f}",
                item.get("stok"),
                item.get("satuan")
            )
            self.tree.insert("", "end", values=values, iid=item.get("barang_id"))
        
        self.update_pagination_controls()

    def filter_table(self):
        self.current_page = 1 # Selalu kembali ke halaman pertama saat filter berubah
        search_term = self.search_var.get().lower()
        if not search_term:
            self.filtered_data = self.local_barang_data
        else:
            self.filtered_data = [
                item for item in self.local_barang_data
                if search_term in item.get("nama_barang", "").lower() or
                   search_term in item.get("nama_kategori", "").lower()
            ]
        self.populate_table(self.filtered_data)

    def on_item_select(self, event):
        if self.tree.selection():
            self.edit_button.config(state="normal")
            self.delete_button.config(state="normal")
        else:
            self.edit_button.config(state="disabled")
            self.delete_button.config(state="disabled")

    def update_pagination_controls(self):
        self.page_label.config(text=f"Halaman {self.current_page} / {self.total_pages}")
        self.prev_button.config(state="normal" if self.current_page > 1 else "disabled")
        self.next_button.config(state="normal" if self.current_page < self.total_pages else "disabled")

    def prev_page(self):
        if self.current_page > 1:
            self.current_page -= 1
            self.populate_table(self.filtered_data)

    def next_page(self):
        if self.current_page < self.total_pages:
            self.current_page += 1
            self.populate_table(self.filtered_data)

    def get_selected_item_data(self):
        selected_iid = self.tree.focus()
        if not selected_iid:
            return None
        
        for item in self.local_barang_data:
            if str(item.get("barang_id")) == str(selected_iid):
                return item
        return None

    def open_add_form(self):
        BarangForm(self, kategori_list=self.kategori_list)

    def open_edit_form(self):
        selected_item = self.get_selected_item_data()
        if selected_item:
            BarangForm(self, item_data=selected_item, kategori_list=self.kategori_list)
        else:
            messagebox.showwarning("Peringatan", "Pilih barang yang ingin diedit terlebih dahulu.")

    def delete_item(self):
        selected_item = self.get_selected_item_data()
        if not selected_item:
            messagebox.showwarning("Peringatan", "Pilih barang yang ingin dihapus.")
            return

        barang_id = selected_item["barang_id"]
        nama_barang = selected_item["nama_barang"]

        if messagebox.askyesno("Konfirmasi Hapus", f"Apakah Anda yakin ingin menghapus '{nama_barang}'?"):
            response = barang_handler.delete_barang(barang_id)
            if response.get("status") == "success":
                messagebox.showinfo("Sukses", response.get("message"))
                self.sync_data()
            else:
                messagebox.showerror("Gagal", response.get("message", "Terjadi kesalahan."))
