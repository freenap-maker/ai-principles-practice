# 25강 실습: 기온으로 아이스크림 판매량 예측하기 (추가 설치 없이 실행됩니다)
# (기온, 팔린 개수) 연습용으로 지어낸 자료. 순서는 미리 섞어 두었다.
data = [(22, 47), (31, 86), (27, 66), (24, 58), (33, 91),
        (29, 74), (20, 41), (26, 67), (35, 99), (30, 83),
        (23, 50), (28, 70), (25, 62), (32, 86), (21, 45),
        (34, 97), (27, 71), (23, 54), (30, 78), (33, 95)]

# 1. 세 묶음으로 나누기
train = data[0:12]
valid = data[12:16]
test = data[16:20]
print("나눈 개수", len(train), len(valid), len(test))

# 2. 기온을 다루기 좋은 크기로 바꾸기 (훈련 데이터의 평균만 쓴다)
mean_t = sum(t for t, y in train) / len(train)
mean_y = sum(y for t, y in train) / len(train)
print("훈련 평균 기온", round(mean_t, 2), "평균 판매", round(mean_y, 2))


def scale(t):
    return (t - mean_t) / 10


# 3. 직선 모델을 경사하강법으로 학습
w = 0
b = 0
rate = 0.1
for step in range(1000):
    slope_w = 0
    slope_b = 0
    for t, y in train:
        error = w * scale(t) + b - y
        slope_w = slope_w + 2 * error * scale(t) / len(train)
        slope_b = slope_b + 2 * error / len(train)
    w = w - rate * slope_w
    b = b - rate * slope_b
print("학습한 손잡이", round(w, 2), round(b, 2))


# 4. 비교할 세 모델
def average_model(t):
    return mean_y


def nearest_model(t):
    near = min(train, key=lambda row: abs(row[0] - t))
    return near[1]


def line_model(t):
    return w * scale(t) + b


def mse(model, rows):
    return sum((model(t) - y) ** 2 for t, y in rows) / len(rows)


for name, model in [("평균", average_model), ("가까운 이웃", nearest_model),
                    ("직선", line_model)]:
    print(name, "훈련", round(mse(model, train), 2),
          "검증", round(mse(model, valid), 2))

# 5. 고른 모델만 마지막에 한 번 시험
print("직선 시험 손실", round(mse(line_model, test), 2))
for t, y in test:
    print(t, "도 예측", round(line_model(t), 1), "실제", y)
print("50도 예측", round(line_model(50), 1))
