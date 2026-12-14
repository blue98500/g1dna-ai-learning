from pathlib import Path
from openpyxl import load_workbook

BASE_DIR = Path(__file__).parent
XLSL = BASE_DIR / "estimate_sample.xlsx"

wb = load_workbook(XLSL)
ws = wb.active
for row in ws.iter_rows(min_row=2, values_only=True):
    print(row)

    