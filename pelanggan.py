import tkinter as tk
from tkinter import ttk, messagebox
from belakang import pelanggan_handler

class PelangganForm(tk.Toplevel):
    """Jendela untuk menambah atau mengedit data pelanggan."""
    def __init__(self, parent, item_data=None):
        super().__init__(parent)
        self.parent = parent
        self.item_data = item_data

        self.title("Edit Pelanggan" if item_data else "Tambah Pelanggan")
        self.geometry("400x200")
        self.resizable(False, False)
        self.transient(parent)
        self.grab_set()

        self.create_widgets()
        if self.item_data:
            self.load_data()

    def create_widgets(self):
        frame = ttk.Frame(self, padding="10")
        frame.pack(fill="both", expand=True)

        fields = ["Nama Pelanggan", "Alamat", "No. Telepon"]
        self.entries = {}

        for i, field in enumerate(fields):
            ttk.Label(frame, text=f"{field}:").grid(row=i, column=0, sticky="w", padx=5, pady=5)
            self.entries[field] = ttk.Entry(frame)
            self.entries[field].grid(row=i, column=1, sticky="ew", padx=5, pady=5)

        frame.columnconfigure(1, weight=1)

        save_button = ttk.Button(frame, text="Simpan", command=self.save, style="Accent.TButton")
        save_button.grid(row=len(fields), column=1, sticky="e", padx=5, pady=15)

    def load_data(self):
        self.entries["Nama Pelanggan"].insert(0, self.item_data.get("nama_pelanggan", ""))
        self.entries["Alamat"].insert(0, self.item_data.get("alamat", ""))
        self.entries["No. Telepon"].insert(0, self.item_data.get("no_telepon", ""))

    def save(self):
        try:
            data = {
                "nama_pelanggan": self.entries["Nama Pelanggan"].get(),
                "alamat": self.entries["Alamat"].get(),
                "no_telepon": self.entries["No. Telepon"].get(),
            }

            if not data["nama_pelanggan"]:
                messagebox.showerror("Error", "Nama pelanggan tidak boleh kosong.", parent=self)
                return

            if self.item_data: # Update
                response = pelanggan_handler.update_pelanggan(self.item_data["pelanggan_id"], data)
            else: # Create
                response = pelanggan_handler.add_pelanggan(data)

            if response.get("status") == "success":
                messagebox.showinfo("Sukses", response.get("message"), parent=self.parent)
                self.parent.sync_data()
                self.destroy()
            else:
                messagebox.showerror("Gagal", response.get("message", "Terjadi kesalahan."), parent=self)

        except Exception as e:
            messagebox.showerror("Error", f"Terjadi kesalahan: {e}", parent=self)

class PelangganPage(ttk.Frame):
    """
    Kelas untuk Frame yang berisi UI Halaman Manajemen Pelanggan.
    """
    def __init__(self, parent):
        super().__init__(parent)
        self.local_data = []
        self.filtered_data = []
        self.items_per_page = 34
        self.current_page = 1

        self.create_widgets()
        self.sync_data()

    def create_widgets(self):
        # Frame Atas: Pencarian dan Tombol
        top_frame = ttk.Frame(self, padding="1")
        top_frame.pack(fill="x")

        ttk.Label(top_frame, text="Cari Pelanggan:").pack(side="left", padx=(0, 5))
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

        columns = ("id", "nama", "alamat", "telepon")
        self.tree = ttk.Treeview(tree_frame, columns=columns, show="headings")

        self.tree.heading("id", text="ID")
        self.tree.heading("nama", text="Nama Pelanggan")
        self.tree.heading("alamat", text="Alamat")
        self.tree.heading("telepon", text="No. Telepon")

        self.tree.column("id", width=50, anchor="center")
        self.tree.column("nama", width=250)
        self.tree.column("alamat", width=350)
        self.tree.column("telepon", width=150)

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
        response = pelanggan_handler.get_all_pelanggan()
        if response.get("status") == "success":
            self.local_data = response.get("data", [])
            self.filter_table() # Memfilter dan menampilkan data
        else:
            messagebox.showerror("Gagal Sinkronisasi", response.get("message", "Tidak dapat memuat data pelanggan."))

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
                item.get("pelanggan_id"),
                item.get("nama_pelanggan"),
                item.get("alamat"),
                item.get("no_telepon")
            )
            self.tree.insert("", "end", values=values, iid=item.get("pelanggan_id"))

        self.update_pagination_controls()
        self.on_item_select(None) # Reset status tombol setelah update

    def filter_table(self):
        self.current_page = 1 # Selalu kembali ke halaman pertama saat filter berubah
        search_term = self.search_var.get().lower()
        if not search_term:
            self.filtered_data = self.local_data
        else:
            self.filtered_data = [
                item for item in self.local_data
                if search_term in item.get("nama_pelanggan", "").lower() or
                   search_term in item.get("alamat", "").lower() or
                   search_term in item.get("no_telepon", "").lower()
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
        
        for item in self.local_data:
            if str(item.get("pelanggan_id")) == str(selected_iid):
                return item
        return None

    def open_add_form(self):
        PelangganForm(self)

    def open_edit_form(self):
        selected_item = self.get_selected_item_data()
        if selected_item:
            PelangganForm(self, item_data=selected_item)
        else:
            messagebox.showwarning("Peringatan", "Pilih pelanggan yang ingin diedit terlebih dahulu.")

    def delete_item(self):
        selected_item = self.get_selected_item_data()
        if not selected_item:
            messagebox.showwarning("Peringatan", "Pilih pelanggan yang ingin dihapus.")
            return

        pelanggan_id = selected_item["pelanggan_id"]
        nama_pelanggan = selected_item["nama_pelanggan"]

        if messagebox.askyesno("Konfirmasi Hapus", f"Apakah Anda yakin ingin menghapus '{nama_pelanggan}'?"):
            response = pelanggan_handler.delete_pelanggan(pelanggan_id)
            if response.get("status") == "success":
                messagebox.showinfo("Sukses", response.get("message"))
                self.sync_data()
            else:
                messagebox.showerror("Gagal", response.get("message", "Terjadi kesalahan."))
