import json
from openai import OpenAI
from dotenv import load_dotenv

load_dotenv()
client = OpenAI()
MODEL = "gpt-6.1-terra"


TOOLS = [{
    "type": "function",
    "name": "get_unit_price",
    "description": "공종 이름을 받아 우리 회사 평당 단가(원)를 알려준다",
    "parameters": {
        "type": "object",
        "properties": {"trade": {"type": "string", "description": "공종 이름, 예: 에폭시"}},
        "required": ["trade"],
        "additionalProperties": False,
    },
    "strict": True,
}]

r = client.responses.create(model=MODEL, input="에폭시 바닥 평당 단가가 얼마야?", tools=TOOLS)

for item in r.output:
    print(item.type)
    if item.type == "function_call":
        print("공구:", item.name)
        print("재료:", item.arguments)
        print("지시서 번호:", item.call_id)
        args = json.loads(item.arguments)
        print("꺼낸 공종:", args["trade"])


PRICES = {"에폭시": 150000, "타일": 120000, "방수": 80000} #연습용 단가표

def get_unit_price(trade): #실제로 일하는 공구(내코드)
    return PRICES.get(trade, 0)

for item in r.output:
    if item.type == "function_call":
        args = json.loads(item.arguments) #지시서 재료 : 글자 > 사전
        result = get_unit_price(args["trade"])
        print("실행 결과:", result)

        r2 = client.responses.create(
            model=MODEL,
            previous_response_id=r.id,
            input=[{"type":"function_call_output", "call_id": item.call_id, "output": str(result)}],
            tools=TOOLS,
        )
        print("최종 답:", r2.output_text)

