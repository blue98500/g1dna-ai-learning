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
    data = json.loads(r.output_text)
    print("변환 성공:", type(data))

    

