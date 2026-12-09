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

r = client.responses.create(model=MODEL, input="오늘 부산 날씨 어때?", tools=TOOLS)

for item in r.output:
    print(item.type)
    if item.type == "function_call":
        print("공구:", item.name)
        print("재료:", item.arguments)
        print("지시서 번호:", item.call_id)
        args = json.loads(item.arguments)
        print("꺼낸 공종:", args["trade"])


