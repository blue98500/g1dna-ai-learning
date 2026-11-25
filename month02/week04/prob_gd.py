import numpy as np

#연습용 : 방수 현장 10곳, 한 달 안에 하자 재방문 있었나 (1 = 있음, 0 = 없음)
revisits = np.array([0, 1, 0, 0, 1, 0, 0, 0, 1, 0])

print("재방문 횟수:", revisits.sum())
p = revisits.mean()             #1과0의 평균 = 확률
print(f"재방문 확률: {p:.1f}")
print(f"현장 50곳이면 약 {p * 50:.0f}곳 재방문")

