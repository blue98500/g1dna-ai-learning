from pathlib import Path
from openpyxl import load_workbook

BASE_DIR = Path(__file__).parent
XLSL = BASE_DIR / "estimate_sample.xlsx"

wb = load_workbook(XLSL)
ws = wb.active

def read_lines():
    wb = load_workbook(XLSL)
    ws = wb.active
    lines = []
    for row in ws.iter_rows(min_row=2, values_only=True):
        lines.append({"name": row[0], "qty": row[1], "unit":row[2], "price": row[3]})
    return lines

lines = read_lines()
for line in lines:
    if line["price"] is None:
        print(f"{line['name']}: 단가 없음 → 확인 필요")
    elif line["price"] == 0:
        print(f"{line['name']}: 0원 (서비스)")
    else:
        print(f"{line['name']}: {line['qty'] * line['price']:,}원")


    