import numpy as np

small = [15, 45, 20]

print("목록 × 2:", small * 2)

small_arr = np.array(small)
print("배열 × 2:", small_arr *2)
print("배열 ÷ 3:", small_arr /3)

CARDS = {
    "작은 카페":[15, 45, 20],
    "큰 카페":[30, 90, 40],
    "사무실":[40,60,25],
    "미용실":[12,40,18],
}

base = np.array(CARDS["작은 카페"])

for name, card in CARDS.items():
    v = np.array(card)
    dist = np.linalg.norm(v - base)
    cos = np.dot(base, v) / (np.linalg.norm(base) * np.linalg.norm(v))
    print(f"작은 카페 - {name}: 거리 {dist:5.1f} / 방향 {cos:.3f}")

    