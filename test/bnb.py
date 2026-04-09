import pandas as pd

# Data produk BnB Kids (Nama Produk dan Varian)
data = {
    "Kategori": [
        "Shampoo & Conditioner", "Shampoo & Conditioner", "Shampoo & Conditioner",
        "Shampoo & Conditioner", "Shampoo & Conditioner", "Shampoo & Conditioner",
        "Shampoo & Conditioner", "Shampoo & Conditioner",
        "Hair & Body Wash", "Hair & Body Wash", "Hair & Body Wash",
        "Spray Cologne", "Spray Cologne", "Spray Cologne", "Spray Cologne", "Spray Cologne", "Spray Cologne",
        "Bedak / Body Powder", "Bedak / Body Powder", "Bedak / Body Powder", "Bedak / Body Powder",
        "Pasta Gigi / Dental Care", "Pasta Gigi / Dental Care", "Pasta Gigi / Dental Care"
    ],
    "Nama Produk": [
        "B&B Shampoo & Conditioner Fruity Fun", "B&B Kids Shampoo and Conditioner Orange 200ml",
        "B&B Kids Shampoo & Conditioner Sweet Floral 200ml", "B&B Kids Shampoo & Conditioner Thick & Shine 200 Ml",
        "B&B Kids Shampoo and Conditioner Blossom Powerpuff Girls Str",
        "B&B Kids Shampoo & Conditioner Butterfly / Rainbow Dash 200ml",
        "B&B Kids Shampoo & Conditioner Buttercup / Kiwi Melon 200ml",
        "B&B Shampoo Bloom 100ml",
        "B&B Kids Hair & Body Wash Pinkie Pie 280ml", "B&B Kids Hair & Body Wash Rainbow Dash 280ml",
        "B&B Kids Hair & Body Wash Riko 250ml",
        "B&B Kids Spray Cologne Blossom Strawberry 60ml", "B&B Kids Spray Cologne Rainbow Dash 125ml",
        "B&B Kids Spray Cologne Buttercup Kiwi Melon 125ml", "B&B Kids Spray Cologne Bubbles 125ml",
        "B&B Kids Spray Cologne Tutti Frutti / Kiwi Melon 100ml", "B&B Kids Spray Cologne Justice League 125ml",
        "B&B Kids Buttercup Powder 150g", "B&B Kids Body Powder Blossom Strawberry 150g",
        "B&B Kids Antibacterial Bubbles Lychee Body Powder 60g", "BNB Baby Powder 60g",
        "B&B Kids Toothpaste Strawberry Tube 45‑50g", "B&B Kids Toothpaste Orange Tube 45‑50g",
        "B&B Kids Toothpaste Floride Calcium Xylitol"
    ],
    "Varian": [
        "Fruity Fun", "Orange", "Sweet Floral", "Thick & Shine", "Blossom / Powerpuff Girls",
        "Butterfly / Rainbow Dash", "Buttercup / Kiwi Melon", "Bloom",
        "Pinkie Pie", "Rainbow Dash", "Riko",
        "Blossom Strawberry", "Rainbow Dash", "Buttercup Kiwi Melon", "Bubbles",
        "Tutti Frutti / Kiwi Melon", "Justice League",
        "Buttercup", "Blossom / Strawberry", "Bubbles / Lychee", "Merah Muda / Hijau",
        "Strawberry", "Orange", "Strawberry / Riko / Powerpuff"
    ]
}

# Buat DataFrame
df = pd.DataFrame(data)

# Simpan ke file XLSX
file_path = "BnB_Kids_Products.xlsx"
df.to_excel(file_path, index=False)

print(f"File '{file_path}' berhasil dibuat!")
