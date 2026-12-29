"""26강 실습: 지수와 로그를 숫자로 확인하기 (파이썬만 있으면 됩니다)"""
import math

# 1. 두 배씩 열 번
print("두 배씩:", [2 ** n for n in range(11)])
print("반씩:", [2.0 ** -n for n in range(4)])

# 2. 로그: 몇 번 곱했는지 되묻기
print("log2(1024) =", math.log2(1024), " log10(1000000) =", math.log10(1_000_000))
print("log2(8) + log2(4) =", math.log2(8) + math.log2(4), " log2(32) =", math.log2(32))

# 3. e: 이자를 잘게 나누면 다가가는 수
for n in (1, 2, 12, 365, 1_000_000):
    print("1년을", n, "번으로 나누면", round((1 + 1 / n) ** n, 5))
print("e =", round(math.e, 5))

# 4. 확률의 벌점: 정답에 준 확률의 로그를 구해 부호를 뒤집는다
for p in (1.0, 0.9, 0.5, 0.25, 0.1, 0.01):
    print("확률", p, "벌점", round(-math.log(p) + 0.0, 3))

# 5. 작은 확률을 200번 곱하면 컴퓨터는 0으로 본다. 로그로 더하면 멀쩡하다
prod, logsum = 1.0, 0.0
for _ in range(200):
    prod *= 0.01
    logsum += math.log(0.01)
print("곱:", prod, " 로그의 합:", round(logsum, 2))

# 6. 해 보기: 두 모델의 벌점 평균 비교
A = [0.8, 0.7, 0.6, 0.9]          # 고르게 맞힌 모델이 정답에 준 확률
B = [0.99, 0.99, 0.99, 0.01]      # 세 번은 완벽, 한 번은 확신하고 틀린 모델
for name, ps in (("A", A), ("B", B)):
    print(name, "벌점 평균", round(sum(-math.log(p) for p in ps) / len(ps), 3))
