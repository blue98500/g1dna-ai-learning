from pathlib import Path
from openpyxl import Workbook, load_workbook
import json
from openai import OpenAI
from dotenv import load_dotenv

BASE_DIR = Path(__file__).parent
XLSL = BASE_DIR / "estimate_sample.xlsx"
CLASSIFIED = BASE_DIR / "classified.json"

load_dotenv()
client = OpenAI()
MODEL = "gpt-6.1-terra"

TRADES = ["철거", "목공", "도장", "바닥", "타일", "전기", "설비","간판", "기타"]
RULES = """우리 회사 공종 기준:
- 전기: 전원선 배선과 인출까지. 다은 업체 설비에 연결하는 일은 포함하지 않는다.
- 간판: 간판 제작, 설치, 간판 조명 연결.
- 도장: 페인트, 에폭시 같은 칠, 코팅.
- 철거: 기존 마감 철거와 폐기물 반출.
- 기타: 청소 등 의 공종에 속하지 않은 일."""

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
        instructions=RULES,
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
    totals[line["trade"]] = totals.get(line["trade"], 0) + amount
    grand += amount

print(totals)
print("합계:", f"{grand:,}원")
print("확인 필요:", check)

ANSWER = {
    "기존 바닥 데코타일 철거": "철거",
    "폐기물 반출": "철거",
    "벽체 각재 덧대기 및 석고보드": "목공",
    "천장 석고보드 2겹": "목공",
    "벽·천장 친환경 페인트": "도장",
    "바닥 에폭시 코팅": "도장",
    "주방 벽 타일 덧방": "타일",
    "조명 배선 및 LED 다운라이트": "전기",
    "콘센트 증설": "전기",
    "주방 급배수 연장": "설비",
    "간판 조명 연결": "간판",
    "준공 청소": "기타",
}

hit = 0
for line in lines:
    mine = ANSWER[line["name"]]
    if line["trade"] == mine:
        hit +=1
    else:
        print(f"다름:{line['name']} - AI {line['trade']} / 나 {mine} / AI 이유: {line['reason']}")
print(f"맞힌 수: {hit}/{len(lines)}")

print()
print(f"{'공종':<6}{'금액':>14}{'비율':>8}")
for trade in TRADES:
    if trade in totals:
        amount = totals[trade]
        print(f"{trade:<6}{amount:>13,}원{amount / grand * 100:>7.1f}%")
print(f"{'합계':<6}{grand:>13,}원")
for name in check:
    print(f"⚠️ 단가 확인 필요: {name}")

wb = Workbook()
ws = wb.active
ws.title = "공종별 합계"
ws.append(["공종", "금액(원)"])
for trade in TRADES:
    if trade in totals:
        ws.append([trade, totals[trade]])
ws.append(["합계", grand])
for name in check:
    ws.append([f"확인 필요: {name}", None])
wb.save(BASE_DIR / "summary.xlsx")
print("→ 저장:", BASE_DIR / "summary.xlsx")

BASE_PRICE = {
    "기존 바닥 데코타일 철거": 15000,
    "폐기물 반출": 350000,
    "벽체 각재 덧대기 및 석고보드": 80000,
    "천장 석고보드 2겹": 70000,
    "벽·천장 친환경 페인트": 28000,
    "바닥 에폭시 코팅": 95000,
    "주방 벽 타일 덧방": 120000,
    "조명 배선 및 LED 다운라이트": 45000,
    "콘센트 증설": 45000,
    "간판 조명 연결": 300000,
    "준공 청소": 200000,
}

LIMIT = 20

print()
for line in lines:
    base = BASE_PRICE.get(line["name"])
    if line["price"] is None:
        status = "견적 단가 빈칸"
    elif line["price"] == 0:
        status = "서비스(0원)"
    elif base is None:
        status = "기준 단가 없음"
    else:
        diff = (line["price"] - base) / base * 100
        if diff > LIMIT:
            status = f"높음 +{diff:.1f}%"
        elif diff < -LIMIT:
            status = f"낮음 {diff:.1f}%"
        else:
            status = "정상"
    line["status"] = status
    print(f"{line['name']:<20} {status}")

abnormal =[]
for line in lines:
    if "높음" in line["status"] or "낮음" in line["status"]:
        abnormal.append(f"{line['name']} ({line['status']})")

report = {
    "현장": "연습용 20평 카페",
    "합계": grand,
    "공종별": totals,
    "이상단가": abnormal,
    "확인필요": check,
    "기준없음":[],
    "검수": f"{hit}/{len(lines)}",
}
for line in lines:
    if line["status"] == "기준 단가 없음":
        report["기준없음"].append(line["name"])

REPORT = BASE_DIR / "report.json"
with open(REPORT, "w", encoding="utf-8") as f:
    json.dump(report, f, ensure_ascii=False, indent=2)
print("→ 보고서:", REPORT)
print(report["이상단가"][0])

SUMMARY_RULES = """너는 인테리어 현장 소장의 보고서 비서다.
주어진 JSON의 숫자는 그대로만 쓰고, 새로 계산하거나 반올림하지 않는다.단, 금액에는 세 자리마다 쉼표를 붙인다.
건축주에게 보낼 요약을 정확히 3줄로 쓴다: 합계, 이상 단가, 확인이 필요한 항목."""

r = client.responses.create(
    model=MODEL,
    instructions=SUMMARY_RULES,
    input=json.dumps(report, ensure_ascii=False),
)
summary = r.output_text
print()
print(summary)

checks = {
    "합계": f"{grand:,}",
    "간판": "간판",
}

for line in lines:
    if "높음" in line["status"]:
        checks[line["name"]] = line["name"]

ok = 0
for label in checks:
    if checks[label] in summary:
        ok += 1
    else:
        print(f"요약에 빠짐: {label} → '{checks[label]}'")
print(f"요약 검수: {ok}/{len(checks)}")

report["요약"] = summary
with open(REPORT, "w", encoding="utf-8") as f:
    json.dump(report, f, ensure_ascii=False, indent=2)
