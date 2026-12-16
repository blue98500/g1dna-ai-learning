from pathlib import Path
from openpyxl import load_workbook
import json
from openai import OpenAI
from dotenv import load_dotenv

BASE_DIR = Path(__file__).parent
XLSL = BASE_DIR / "estimate_sample.xlsx"
CLASSIFIED = BASE_DIR / "classified.json"

load_dotenv()
client = OpenAI()
MODEL = "gpt-6.1-terra"

TRADES = ["철거", "목공", "도장", "바닥", "타일", "전기", "설비", "기타"]

SCHEMA = {
    "type": "object",
    "properties":{
        "trade": {"type": "string", "enum": TRADES},
        "reason": {"type" : "string"},
    },
    "required": ["trade", "reason"],
    "additionalProperties": False,
}

def classify(name):
    r = client.responses.create(
        model=MODEL,
        input=f"인테리어 견적 품명을 공종 하나로 분류해줘: {name}",
        text={"format": {"type": "json_schema", "name": "trade", "schema": SCHEMA, "strict": True }}
    )
    return json.loads(r.output_text)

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
# for line in lines:
#     if line["price"] is None:
#         print(f"{line['name']}: 단가 없음 → 확인 필요")
#     elif line["price"] == 0:
#         print(f"{line['name']}: 0원 (서비스)")
#     else:
#         print(f"{line['name']}: {line['qty'] * line['price']:,}원")

# for line in lines:
#     result = classify(line["name"])
#     line["trade"] = result["trade"]
#     line["reason"] = result["reason"]
#     print(f"{line['name']:<20} → {line['trade']}")

# with open(CLASSIFIED, "w", encoding="utf-8") as f:
#     json.dump(lines, f, ensure_ascii=False, indent=2)
# print("→ 저장:", CLASSIFIED)

with open(CLASSIFIED, "r", encoding="utf-8") as f:
    lines = json.load(f)

totals = {}
check = []
grand = 0
for line in lines:
    if line["price"] is None:
        check.append(line["name"])
        continue
    amount = line["qty"] * line["price"]
    totals[line["trade"]] += amount                    # (내 코드) 칸이 있다고 믿고 바로 더하기
    grand += amount

print(totals)
print("합계:", f"{grand:,}원")
print("확인 필요:", check)