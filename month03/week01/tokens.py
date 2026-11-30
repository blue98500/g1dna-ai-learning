import tiktoken

enc = tiktoken.get_encoding("o200k_base")

text = "cafe floor epoxy"
ids = enc.encode(text)

print("토큰 수:", len(ids))
print("토큰 번호:", ids)
for i in ids:
    print(i, "→", repr(enc.decode([i])))

PAIRS = [
    ("카페 바닥 에폭시 시공", "epoxy floor for cafe"),
    ("옥상 우레탄 방수 공사", "rooftop urethane waterproofing"),
    ("사무실 천장 조명 교체", "office ceiling light replacement"),
]

for ko, en in PAIRS:
    print(f"{len(enc.encode(ko)):3d} / {len(enc.encode(en)):3d} {ko}|{en}")

