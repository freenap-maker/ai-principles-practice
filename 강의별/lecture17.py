# 17강 실습: 두 가지 손실 비교하기 (추가 설치 없이 실행됩니다)


def mae(errors):
    """평균 오차: 부호를 뗀 오차의 평균"""
    return sum(abs(e) for e in errors) / len(errors)


def mse(errors):
    """평균 제곱 오차: 제곱한 오차의 평균"""
    return sum(e ** 2 for e in errors) / len(errors)


# 1. 부호를 그대로 두고 평균 내면
print("그냥 평균:", sum([3, -3]) / 2)

# 2. 마루와 나래의 오차
maru = [2, -2, 2, -2]
narae = [0, 0, 0, 8]
print("마루:", mae(maru), mse(maru))
print("나래:", mae(narae), mse(narae))

# 3. 연필 값 모델의 손실 (값의 단위는 백 원)
counts = [2, 4, 5]
reals = [6, 12, 15]
for w in [1, 2, 3, 4, 5]:
    errors = [w * x - y for x, y in zip(counts, reals)]
    print(w, errors, mse(errors))
