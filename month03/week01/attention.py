import numpy as np

VOCAB = {"카페": 0, "바닥": 1, "마루": 2, "견적": 3}
TABLE = np.array([
    [0.9, 0.1, 0.0],
    [0.1, 0.9, 0.2],
    [0.2, 0.8, 0.3],
    [0.0, 0.1, 0.9]
])

def lookup(word):
    return TABLE[VOCAB[word]]

def cosine(a,b):
    return np.dot(a, b)/ (np.linalg.norm(a) * np.linalg.norm(b))

print("바닥 좌표:", lookup("바닥"))
print(f"바닥-마루: {cosine(lookup('바닥'), lookup('마루')):.3f}")
print(f"바닥-견적: {cosine(lookup('바닥'), lookup('견적')):.3f}")

SENTENCE = ["카페", "바닥", "마루"]
vectors = np.array([lookup(w) for w in SENTENCE])

q = lookup("바닥")
scores = vectors @ q
wights = scores / scores.sum()

for w, s, a in zip(SENTENCE, scores, wights):
    print(f"바닥 → {w}: 점수 {s:.2f} / 참고 비율 {a:.2f}")


