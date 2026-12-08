import json
from openai import OpenAI
from dotenv import load_dotenv

load_dotenv()
client = OpenAI()
MODEL = "gpt-6.1-terra"

MEMO = "카페 바닥 에폭시 33평, 자재비 450만, 인건비 300만, 공사 5일"    #연습용

for i in range(3):
    r = client.responses.create(model=MODEL, input=f"이 견적 메모를 json으로 정리해줘: {MEMO}")
    print(f"--- {i + 1}번째 ---")
    print(r.output_text)
    #data = json.loads(r.output_text)
    #print("변환 성공:", type(data))

    
SCHEMA = {
    "type": "object",
    "properties": {
        "trade": {"type": "string"},
        "area_py": {"type": "number"},
        "material": {"type": "integer"},
        "labor": {"type": "integer"},
        "days": {"type": "integer"},
    },
    "required" : ["trade", "area_py", "material", "labor", "days"],
    "additionalProperties": False,
}

r = client.responses.create(
    model=MODEL,
    input=f"이 견적 메모를 정리해줘: {MEMO}",
    text={"format": {"type": "json_schema", "name": "estimate", "schema": SCHEMA, "strict": True}},   
)
print(r.output_text)
data = json.loads(r.output_text)
print("합계:", data["material"] + data["labor"])

MEMOS = [
    "카페 바닥 에폭시 33평, 자재비 450만, 인건비 300만, 공사5일",
    "미용실 벽 타일 12평, 자재비 180만원, 인건비 220만 원, 4일",
    "사무실 천장 조명 교체 25평 / 자재 320만 / 인건비 150만 / 공사기간 3일",
]

for memo in MEMOS:
    r = client.responses.create(
        model=MODEL,
        input=f"이 견적 메모를 정리해줘: {memo}",
        text={"format": {"type": "json_schema", "name": "estimate", "schema": SCHEMA, "strict": True}},      
    )
    d = json.loads(r.output_text)
    total = d["material"] + d["labor"]
    print(f"{d['trade']:<12} {d['area_py']:>5}평 합계 {total:>10,}원 평당 {total / d['area_py']:>9,.0f}원")