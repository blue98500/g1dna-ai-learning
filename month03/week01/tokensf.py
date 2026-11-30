import tiktoken

enc = tiktoken.get_encoding("o200k_base")

text = "cafe floor epoxy"
ids = enc.encode(text)

print("토큰 수:", len(ids))
print("토큰 번호:", ids)
for i in ids:
    print(i, "→", repr(enc.decode([i])))

