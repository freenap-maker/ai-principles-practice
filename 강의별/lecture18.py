# 18강 실습: 점 사이로 직선 긋기 (추가 설치 없이 실행됩니다)
hours = [1, 2, 3, 4, 5]
scores = [50, 60, 65, 80, 85]  # 연습용으로 지어낸 점수


def predict(w, b, x):
    return w * x + b


def mse(w, b):
    total = 0
    for x, y in zip(hours, scores):
        error = predict(w, b, x) - y
        total = total + error ** 2
    return total / len(hours)


# 1. 눈대중으로 그은 직선 세 개
for w, b in [(5, 50), (10, 40), (9, 41)]:
    print(w, b, mse(w, b))

# 2. 기울기 0~20, 절편 0~100을 모두 해 보기
best = (0, 0)
tries = 0
for w in range(21):
    for b in range(101):
        tries = tries + 1
        if mse(w, b) < mse(best[0], best[1]):
            best = (w, b)
print("해 본 직선:", tries, "가장 좋은 직선:", best)

# 3. 새 입력으로 예측
print(predict(9, 41, 3.5))
print(predict(9, 41, 10))
