"""30강 실습: 경사하강법 열 걸음과 역전파 검산"""
import math
import numpy as np

# 1. 직선 학습: 공부 시간으로 점수 맞히기
X, Y = [1, 2, 3, 4], [2, 3, 5, 6]

def descend(lr, steps):
    w = b = 0.0
    log = []
    for _ in range(steps):
        gw = gb = 0.0
        for x, y in zip(X, Y):
            err = w * x + b - y              # 예측 − 정답
            gw += 2 * err * x / len(X)
            gb += 2 * err / len(X)
        w -= lr * gw                         # 기울기의 반대쪽으로
        b -= lr * gb
        loss = sum((w * x + b - y) ** 2 for x, y in zip(X, Y)) / len(X)
        log.append((round(w, 3), round(b, 3), round(loss, 4)))
    return log

for lr, n in ((0.05, 10), (0.005, 10), (0.25, 3)):
    log = descend(lr, n)
    print("학습률", lr, "처음 세 걸음", log[:3], "마지막", log[-1])

# 2. 시그모이드와 교차 엔트로피
sig = lambda z: 1 / (1 + math.exp(-z))
print("시그모이드", {z: round(sig(z), 3) for z in (-5, -2, 0, 2, 2.4, 5)})
print("벌점", {p: round(-math.log(p), 3) for p in (0.9, 0.5, 0.1, 0.01)})

# 합격 예측 뉴런이 틀렸을 때의 한 걸음 (공부 3시간, 수면 6시간, 실제로는 불합격 = 0)
w, b, inp, t = [0.8, 0.5], -3.0, [3, 6], 0
for step in range(2):
    p = sig(w[0] * inp[0] + w[1] * inp[1] + b)
    print("합격 확률", round(p, 3), "벌점", round(-math.log(1 - p), 3))
    dz = p - t                               # 확률 − 정답
    w = [wi - 0.01 * dz * xi for wi, xi in zip(w, inp)]
    b -= 0.01 * dz

# 확신하고 틀렸을 때(정답 1에 0.01을 줌) 점수 z에 전달되는 기울기
p = 0.01
print("제곱 오차", round(2 * (p - 1) * p * (1 - p), 4), "교차 엔트로피", round(p - 1, 2))

# 3. 역전파: 뒤에서 앞으로 한 번
def forward(w1, w2, x=2.0, t=4.0):
    h = max(0.0, w1 * x)
    y = w2 * h
    return h, y, (y - t) ** 2

w1, w2, x, t = 0.5, 3.0, 2.0, 4.0
h, y, L = forward(w1, w2)
dy = 2 * (y - t)                             # 손실이 y에 반응하는 정도
dw2 = dy * h
dh = dy * w2                                 # 뒤에서 받은 값에 자기 몫을 곱한다
slope = 1.0 if h > 0 else 0.0                # ReLU의 배율: 양수면 1, 아니면 0
dw1 = dh * slope * x
print("역전파", dy, dw2, dh, dw1)

# 4. 검산: 아주 조금 움직여서 잰 기울기 (28강)
e = 1e-4
n1 = (forward(w1 + e, w2)[2] - forward(w1 - e, w2)[2]) / (2 * e)
n2 = (forward(w1, w2 + e)[2] - forward(w1, w2 - e)[2]) / (2 * e)
print("재 본 기울기", round(n1, 4), round(n2, 4))
new = forward(w1 - 0.01 * dw1, w2 - 0.01 * dw2)
print("고친 뒤 출력과 손실", round(new[1], 4), round(new[2], 4))

# 5. 과적합: 점 9개로 훈련, 5개로 검증
rng = np.random.RandomState(7)
xs = np.linspace(0, 1, 14)
ys = np.sin(2 * np.pi * xs) + rng.normal(0, 0.25, 14)
idx = rng.permutation(14)
tr, va = idx[:9], idx[9:]
for d in (1, 3, 8):
    c = np.polyfit(xs[tr], ys[tr], d)
    err = lambda i: float(np.mean((np.polyval(c, xs[i]) - ys[i]) ** 2))
    print("차수", d, "훈련", round(err(tr), 3), "검증", round(err(va), 3))
