import numpy as np

WORDS = ["카페", "바닥", "견적"]                #목록
PRICE = {"에폭시": 150000, "타일" : 120000}     #사전
ARR = np.array([0.1, 0.9, 0.2])                #배열

print(WORDS[1])
print(PRICE["타일"])
print(ARR[1])
print(WORDS[0], WORDS[-1])

import json

text = '{"trade": "에폭시", "price": 150000}'   #AI가 보내 주는건 '글자'
data = json.loads(text)
print(type(text), type(data))
print(data["price"] + 1000)
# print(text["price"])
