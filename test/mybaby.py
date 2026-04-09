import pandas as pd

data = [

    # ================= SABUN BATANG =================
    ["Soap Healthy & Protect 60", "Sabun Batang", "Healthy & Protect", "60 gr"],
    ["Soap Healthy & Protect 75", "Sabun Batang", "Healthy & Protect", "75 gr"],
    ["Soap Sweet Floral 60", "Sabun Batang", "Sweet Floral", "60 gr"],
    ["Soap Sweet Floral 75", "Sabun Batang", "Sweet Floral", "75 gr"],
    ["Soap Fresh Fruity 60", "Sabun Batang", "Fresh Fruity", "60 gr"],
    ["Soap Fresh Fruity 75", "Sabun Batang", "Fresh Fruity", "75 gr"],

    # ================= TELON & OIL =================
    ["Telon Plus Eucalyptus 60", "Minyak Telon", "Eucalyptus", "60 ml"],
    ["Telon Plus Eucalyptus 90", "Minyak Telon", "Eucalyptus", "90 ml"],
    ["Telon Plus Eucalyptus 150", "Minyak Telon", "Eucalyptus", "150 ml"],
    ["Telon Plus Lavender 60", "Minyak Telon", "Lavender", "60 ml"],
    ["Telon Plus Lavender 90", "Minyak Telon", "Lavender", "90 ml"],
    ["Telon Plus Lavender 150", "Minyak Telon", "Lavender", "150 ml"],
    ["Oil Plus Citronella", "Minyak Bayi", "Citronella", "90 ml"],

    # ================= POWDER / BEDAK =================
    ["Powder Telon Plus 68", "Bedak Bayi", "Telon Plus", "68 gr"],
    ["Powder Telon Plus 108", "Bedak Bayi", "Telon Plus", "108 gr"],
    ["Powder Telon Plus 159", "Bedak Bayi", "Telon Plus", "159 gr"],
    ["Powder Telon Plus 351", "Bedak Bayi", "Telon Plus", "351 gr"],
    ["Powder Telon Plus 493", "Bedak Bayi", "Telon Plus", "493 gr"],

    ["Powder Calm & Relax 68", "Bedak Bayi", "Calm & Relax", "68 gr"],
    ["Powder Calm & Relax 159", "Bedak Bayi", "Calm & Relax", "159 gr"],
    ["Powder Calm & Relax 230", "Bedak Bayi", "Calm & Relax", "230 gr"],
    ["Powder Calm & Relax 351", "Bedak Bayi", "Calm & Relax", "351 gr"],
    ["Powder Calm & Relax 493", "Bedak Bayi", "Calm & Relax", "493 gr"],
    ["Powder Calm & Relax 574", "Bedak Bayi", "Calm & Relax", "574 gr"],

    ["Powder Healthy & Protect 68", "Bedak Bayi", "Healthy & Protect", "68 gr"],
    ["Powder Healthy & Protect 159", "Bedak Bayi", "Healthy & Protect", "159 gr"],
    ["Powder Healthy & Protect 230", "Bedak Bayi", "Healthy & Protect", "230 gr"],
    ["Powder Healthy & Protect 351", "Bedak Bayi", "Healthy & Protect", "351 gr"],
    ["Powder Healthy & Protect 493", "Bedak Bayi", "Healthy & Protect", "493 gr"],
    ["Powder Healthy & Protect 574", "Bedak Bayi", "Healthy & Protect", "574 gr"],

    # ================= SHAMPOO & BODY WASH =================
    ["Hair & Body Wash Healthy & Protect 100", "Hair & Body Wash", "Healthy & Protect", "100 ml"],
    ["Hair & Body Wash Healthy & Protect 200", "Hair & Body Wash", "Healthy & Protect", "200 ml"],
    ["Hair & Body Wash Healthy & Protect 300", "Hair & Body Wash", "Healthy & Protect", "300 ml"],
    ["Hair & Body Wash Healthy & Protect Refill", "Hair & Body Wash", "Healthy & Protect", "400 ml"],

    ["Shampoo Black & Shine 100", "Shampoo", "Black & Shine", "100 ml"],
    ["Shampoo Black & Shine 200", "Shampoo", "Black & Shine", "200 ml"],
    ["Shampoo Soft & Smooth 100", "Shampoo", "Soft & Smooth", "100 ml"],
    ["Shampoo Soft & Smooth 200", "Shampoo", "Soft & Smooth", "200 ml"],

    # ================= CREAM & LOTION =================
    ["Face & Body Cream Fresh & Moist", "Cream", "Fresh & Moist", "50 gr"],
    ["Face & Body Cream Nourish & Smooth", "Cream", "Nourish & Smooth", "50 gr"],
    ["Face & Body Cream Calm & Relax", "Cream", "Calm & Relax", "50 gr"],
    ["Lotion Healthy & Protect", "Lotion", "Healthy & Protect", "50 ml"],

    # ================= COLOGNE =================
    ["Cologne Gentle Hug", "Cologne", "Gentle Hug", "100 ml"],
    ["Cologne Happy Time", "Cologne", "Happy Time", "100 ml"],
    ["Cologne Lovely Touch", "Cologne", "Lovely Touch", "100 ml"],
    ["Cologne Calming Lullaby", "Cologne", "Calming Lullaby", "100 ml"],

    # ================= WIPES =================
    ["Extra Thick Wipes Antibacterial", "Wipes", "Antibacterial", "10 / 45+45 / 75+75 sheets"],
    ["Extra Thick Wipes Gentle Care", "Wipes", "Gentle Care", "10 / 45+45 / 75+75 sheets"],
    ["Extra Thick Wipes Clean & Fresh", "Wipes", "Clean & Fresh", "10 / 45+45 sheets"],

    # ================= CLEANER & LAUNDRY =================
    ["Multipurpose Liquid Cleanser Refill", "Cleanser", "-", "300 ml"],
    ["Multipurpose Liquid Cleanser Pump", "Cleanser", "-", "450 ml"],
    ["Multipurpose Liquid Cleanser Refill Big", "Cleanser", "-", "700 ml"],

    ["Fabric Softener Lovely Touch", "Laundry", "Lovely Touch", "675 ml / 1400 ml"],
    ["Room Spray Antibacterial", "Room Spray", "Comfort & Soothing", "150 ml"],

]

df = pd.DataFrame(
    data,
    columns=["Nama Produk Detail", "Kategori", "Varian", "Ukuran"]
)

df.to_excel("MYBABY_ALL_PRODUCTS.xlsx", index=False)

print("✅ File MYBABY_ALL_PRODUCTS.xlsx berhasil dibuat")
