# 23강 실습: XOR을 푸는 작은 신경망 (추가 설치 없이 실행됩니다)
inputs = [(0, 0), (0, 1), (1, 0), (1, 1)]
answers = [0, 1, 1, 0]


def relu(z):
    return max(0, z)


# 1. 은닉층이 있는 신경망
def network(x1, x2):
    h1 = relu(1 * x1 + 1 * x2 + 0)
    h2 = relu(1 * x1 + 1 * x2 - 1)
    return h1, h2, 1 * h1 - 2 * h2 + 0


for (x1, x2), answer in zip(inputs, answers):
    print(x1, x2, network(x1, x2), "정답", answer)


# 2. 활성화 함수를 빼면
def no_bend(x1, x2):
    h1 = x1 + x2
    h2 = x1 + x2 - 1
    return h1 - 2 * h2


print("구부리지 않으면", [no_bend(a, b) for a, b in inputs])

# 3. 뉴런 하나로 풀 수 있는지 많은 조합을 해 보기
values = [n / 2 for n in range(-10, 11)]  # -5부터 5까지 0.5 간격
best = 0
tries = 0
for w1 in values:
    for w2 in values:
        for b in values:
            tries = tries + 1
            right = 0
            for (x1, x2), answer in zip(inputs, answers):
                guess = 1 if w1 * x1 + w2 * x2 + b > 0 else 0
                if guess == answer:
                    right = right + 1
            best = max(best, right)
print("해 본 조합", tries, "가장 많이 맞힌 개수", best)
