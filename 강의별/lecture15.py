# 15강 실습: 연필 값 AI를 파이썬으로 (추가 설치 없이 실행됩니다)

# 1. 계산하고 화면에 보여 주기
print(2 * 300)

# 2. 변수에 숫자를 담기
price = 300
count = 4
print(price * count)

# 3. 글자와 숫자는 다르다
print("2" * 3)
print(2 * 3)

# 4. 리스트: 숫자를 순서대로 담기
counts = [2, 4, 5]
reals = [600, 1200, 1500]
print(counts[0], reals[0])

# 5. 반복문: 하나씩 꺼내 같은 일을 하기
for c in counts:
    print(c, "자루는", c * price, "원")


# 6. 함수: 할 일에 이름 붙이기
def predict(w, x):
    return w * x


def loss(w):
    total = 0
    for i in range(3):
        gap = predict(w, counts[i]) - reals[i]
        total = total + abs(gap)
    return total


# 7. 조건문: 손실이 더 작으면 바꿔 적기
best_w = 0
best_loss = loss(0)
for w in [100, 200, 300, 400]:
    print(w, loss(w))
    if loss(w) < best_loss:
        best_w = w
        best_loss = loss(w)
print("가장 좋은 값:", best_w)
