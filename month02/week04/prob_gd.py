import numpy as np

#연습용 : 방수 현장 10곳, 한 달 안에 하자 재방문 있었나 (1 = 있음, 0 = 없음)
revisits = np.array([0, 1, 0, 0, 1, 0, 0, 0, 1, 0])

print("재방문 횟수:", revisits.sum())
p = revisits.mean()             #1과0의 평균 = 확률
print(f"재방문 확률: {p:.1f}")
print(f"현장 50곳이면 약 {p * 50:.0f}곳 재방문")

TARGET = 3.0
LR = 0.1

x = 0.0
for step in range(10):
    grad = 2 *  (x - TARGET)
    x = x - LR * grad
    loss = (x - TARGET) ** 2
    print(f"{step +1:2d}걸음: 높이 {x:.3f} / 오차 {loss:.3f}")
