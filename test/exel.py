import camelot
import openpyxl

# === 1. BACA PDF ===
pdf_path = "Nivea.pdf"
tables = camelot.read_pdf(pdf_path, pages="all")

# === 2. BUAT FILE EXCEL ===
output_excel = "Nivea.xlsx"
wb = openpyxl.Workbook()
wb.remove(wb.active)

for i, table in enumerate(tables):
    ws = wb.create_sheet(f"Tabel_{i+1}")
    data = table.df.values.tolist()
    
    for row in data:
        ws.append(row)

wb.save(output_excel)
print("Selesai! File Excel dibuat:", output_excel)
