# 19강 실습: 손실의 골짜기 살펴보기 (추가 설치 없이 실행됩니다)
counts = [2, 4, 5]
reals = [6, 12, 15]  # 단위는 백 원


def loss(w):
    total = 0
    for x, y in zip(counts, reals):
        total = total + (w * x - y) ** 2
    return total / 3


def slope(w):
    """양쪽으로 조금씩 움직여 잰 기울기"""
    step = 0.01
    return (loss(w + step) - loss(w - step)) / (2 * step)


# 1. 손실 표와 별표 그래프, 그 자리의 기울기
for w in range(7):
    stars = "*" * round(loss(w) / 5)
    print(w, loss(w), round(slope(w), 2), stars)

# 2. 간단한 식 15 x (w - 3)의 제곱과 같은지 확인
for w in range(7):
    print(w, 15 * (w - 3) ** 2, 30 * (w - 3))
