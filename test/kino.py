import pandas as pd

# =============================
# BACA FILE (CSV / EXCEL)
# =============================
file_path = 'kino.xlsx'  # Pastikan file kino.xlsx ada di folder yang sama

if file_path.lower().endswith('.csv'):
    df = pd.read_csv(file_path, header=None)
else:
    df = pd.read_excel(file_path, header=None)

# =============================
# BERSIHKAN DATA
# =============================
# Cari baris header secara otomatis (karena sering ada baris kosong di atas)
header_idx = -1
keywords = ['PRODUCTS', 'NAMA PRODUK', 'PRODUCT', 'NAME']

for i, row in df.iterrows():
    # Cek apakah baris ini mengandung salah satu kata kunci
    row_str = row.astype(str).str.upper().tolist()
    if any(k in row_str for k in keywords):
        header_idx = i
        break

if header_idx != -1:
    # Set header dari baris yang ditemukan
    df.columns = df.iloc[header_idx].astype(str).str.strip().str.upper()
    df = df.iloc[header_idx + 1:].reset_index(drop=True)
else:
    # Fallback: Gunakan baris pertama sebagai header
    df.columns = df.iloc[0].astype(str).str.strip().str.upper()
    df = df.iloc[1:].reset_index(drop=True)

# Normalisasi nama kolom (huruf besar & hapus spasi)
cols = df.columns.str.strip().str.upper().tolist()
new_cols = []
counts = {}
for col in cols:
    if col in counts:
        counts[col] += 1
        new_cols.append(f"{col}_{counts[col]}")
    else:
        counts[col] = 0
        new_cols.append(col)
df.columns = new_cols

# Mapping nama kolom jika berbeda (misal: NAMA PRODUK -> PRODUCTS)
rename_map = {
    'NAMA PRODUK': 'PRODUCTS',
    'PRODUCT': 'PRODUCTS',
    'NAME': 'PRODUCTS',
    'VARIANT': 'VARIAN',
    'SIZE': 'UKURAN'
}
df.rename(columns=rename_map, inplace=True)

# Cek kolom wajib
if 'PRODUCTS' not in df.columns:
    print(f"Error: Kolom 'PRODUCTS' tidak ditemukan. Kolom yang ada: {df.columns.tolist()}")
    exit()

# Buat kolom opsional jika tidak ada agar tidak error
for col in ['VARIAN', 'UKURAN']:
    if col not in df.columns:
        df[col] = ''

df = df.dropna(subset=['PRODUCTS'])

# Pastikan kolom bertipe string
for col in ['PRODUCTS', 'VARIAN', 'UKURAN']:
    df[col] = df[col].fillna('').astype(str)

# =============================
# PECAH VARIAN (SPLIT ROWS)
# =============================
# Pisahkan varian yang menggunakan koma atau garis miring menjadi baris baru
df['VARIAN'] = df['VARIAN'].str.replace('/', ',', regex=False)
df['VARIAN'] = df['VARIAN'].str.split(',')
df = df.explode('VARIAN')

# =============================
# GABUNG NAMA PRODUK
# Format: PRODUCTS, Varian - Ukuran
# =============================
df['Nama Lengkap Produk'] = (
    df['PRODUCTS'].str.strip()
    + ', ' + df['VARIAN'].str.strip().str.replace(r'[()]', '', regex=True)
    + ' - ' + df['UKURAN'].str.strip()
)

# Rapikan jika varian / ukuran kosong
df['Nama Lengkap Produk'] = (
    df['Nama Lengkap Produk']
    .str.replace(',  - ', ' - ', regex=False)
    .str.replace(',  -', ' - ', regex=False)
    .str.replace(',  ', ', ', regex=False)
    .str.strip(' ,-_')
)

# =============================
# FILTER BRAND
# =============================
brands = ['ESKULIN']
pattern = '|'.join(brands)

df_filtered = df[
    df['PRODUCTS'].str.contains(pattern, case=False, na=False)
].copy()

# =============================
# SIMPAN KE EXCEL
# =============================
final_list = df_filtered[['Nama Lengkap Produk']]

output_file = 'ESKULIN.xlsx'
final_list.to_excel(output_file, index=False)

print(f"File berhasil dibuat: {output_file}")
