# 20강 실습: 경사하강법 (추가 설치 없이 실행됩니다)
counts = [2, 4, 5]
reals = [6, 12, 15]  # 단위는 백 원


def loss(w):
    return sum((w * x - y) ** 2 for x, y in zip(counts, reals)) / 3


def slope(w):
    return sum(2 * (w * x - y) * x for x, y in zip(counts, reals)) / 3


# 1. 연필 값: 열 걸음
w = 1
rate = 0.01
for step in range(1, 11):
    w = w - rate * slope(w)
    print(step, round(w, 3), round(loss(w), 3))

# 2. 학습률을 바꿔 다섯 걸음
for rate in [0.001, 0.01, 0.05, 0.1]:
    w = 1
    path = [w]
    for step in range(5):
        w = w - rate * slope(w)
        path.append(round(w, 3))
    print("학습률", rate, path)

# 3. 손잡이 두 개: 공부 시간과 점수
hours = [1, 2, 3, 4, 5]
scores = [50, 60, 65, 80, 85]
w = 0
b = 0
rate = 0.05
for step in range(1, 1001):
    slope_w = 0
    slope_b = 0
    for x, y in zip(hours, scores):
        error = w * x + b - y
        slope_w = slope_w + 2 * error * x / 5
        slope_b = slope_b + 2 * error / 5
    w = w - rate * slope_w
    b = b - rate * slope_b
    if step in [1, 10, 100, 1000]:
        print(step, round(w, 2), round(b, 2))
