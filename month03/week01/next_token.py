import numpy as np

CONTEXT = "카페 바닥 에폭시"
WORDS = ["시공", "철거", "견적", "청소"]
probs = np.array([0.6, 0.2, 0.15, 0.05])

print("확률 합계:", probs.sum())
best = WORDS[np.argmax(probs)]
print(f"{CONTEXT} → 1등 후보: {best}")

rng = np.random.default_rng(42)
for _ in range(5):
    print(f"{CONTEXT} {rng.choice(WORDS, p=probs)}")
