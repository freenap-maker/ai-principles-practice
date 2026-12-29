"""28강 실습: 아주 조금 움직여 기울기 재기 (파이썬만 있으면 됩니다)"""
import math

def slope(f, x, h):                  # 오른쪽으로 h만큼 움직였을 때의 평균 기울기
    return (f(x + h) - f(x)) / h

def slope2(f, x, h=1e-4):            # 양쪽으로 조금씩 움직이는 더 정확한 방법
    return (f(x + h) - f(x - h)) / (2 * h)

square = lambda x: x ** 2
for h in (1, 0.1, 0.01, 0.001):
    print("h =", h, "기울기", round(slope(square, 3, h), 6))
print("너무 작은 h:", slope(square, 3, 1e-16))

print("x²의 미분:", [(x, round(slope2(square, x), 4)) for x in (-2, 0, 1, 3, 5)])
print("eˣ의 미분:", [(x, round(slope2(math.exp, x), 4), round(math.exp(x), 4)) for x in (0, 1, 2)])
print("ln x의 미분:", [(x, round(slope2(math.log, x), 4)) for x in (0.1, 0.5, 1, 2)])

# 양쪽에서 재면 같은 h로도 더 정확하다 (x³, x = 2, 정답 12)
cube = lambda x: x ** 3
print("한쪽", round(slope(cube, 2, 0.1), 4), "양쪽", round(slope2(cube, 2, 0.1), 4))

# 연필 값 모델 (단위 백 원): 손실 = 영수증 세 장의 평균 제곱 오차
counts, reals = [2, 4, 5], [6, 12, 15]
loss = lambda w: sum((w * x - y) ** 2 for x, y in zip(counts, reals)) / 3
exact = lambda w: sum(2 * (w * x - y) * x for x, y in zip(counts, reals)) / 3   # 연쇄 법칙
for w in (1, 2, 3, 4):
    print("w =", w, "손실", loss(w), "잰 기울기", round(slope2(loss, w), 3), "공식", exact(w))

# 손잡이가 둘일 때: 하나씩만 움직인다
L = lambda w, b: (2 * w + b - 6) ** 2
h = 1e-4
print("w 쪽", round((L(1 + h, 1) - L(1 - h, 1)) / (2 * h), 3), "b 쪽", round((L(1, 1 + h) - L(1, 1 - h)) / (2 * h), 3))
