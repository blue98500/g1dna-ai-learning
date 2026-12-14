from pathlib import Path
from openpyxl import Workbook

BASE_DIR = Path(__file__).parent

ROWS = [
    ("기존 바닥 데코타일 철거", 20, "평", 15000),
    ("폐기물 반출", 1, "식", 350000),
    ("벽체 각재 덧대기 및 석고보드", 18, "평", 85000),
    ("천장 석고보드 2겹", 20, "평", 70000),
    ("벽·천장 친환경 페인트", 38, "평", 25000),
    ("바닥 에폭시 코팅", 20, "평", 130000),
    ("주방 벽 타일 덧방", 4, "평", 120000),
    ("조명 배선 및 LED 다운라이트", 24, "개", 45000),
    ("콘센트 증설", 6, "개", 60000),
    ("주방 급배수 연장", 1, "식", 800000),
    ("간판 조명 연걸", 1, "식", None),
    ("준공 청소", 1, "식", 0),
]

wb = Workbook()
ws = wb.active
ws.title = "견적"
ws.append(["품명", "수량", "단위", "단가"])
for row in ROWS:
    ws.append(row)
wb.save(BASE_DIR / "estimate_sample.xlsx")
print(".→ 만듦:", BASE_DIR / "estimate_sample.xlsx")
