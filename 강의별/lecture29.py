"""29강 실습: 주사위 실험으로 확률분포 확인하기 (파이썬만 있으면 됩니다)"""
import random
from collections import Counter
random.seed(29)

# 1. 많이 던질수록 비율이 1/6에 가까워진다
for n in (12, 120, 1200, 120000):
    c = Counter(random.randint(1, 6) for _ in range(n))
    print(n, "번:", [round(c[k] / n, 3) for k in range(1, 7)])

# 2. 평균도 3.5에 가까워진다
for n in (10, 100, 10000):
    print(n, "번 평균", round(sum(random.randint(1, 6) for _ in range(n)) / n, 3))

# 3. 주사위 두 개의 합
exact = Counter(a + b for a in range(1, 7) for b in range(1, 7))
N = 36000
sim = Counter(random.randint(1, 6) + random.randint(1, 6) for _ in range(N))
for s in range(2, 13):
    print("합", s, "계산", f"{exact[s]}/36 = {exact[s] / 36:.3f}", "실험", round(sim[s] / N, 3))

# 4. 조건부 확률: 100일의 날씨 기록
days = [("흐림", "비")] * 20 + [("흐림", "안 옴")] * 20 + [("맑음", "비")] * 3 + [("맑음", "안 옴")] * 57
cloudy = [d for d in days if d[0] == "흐림"]
rainy = [d for d in days if d[1] == "비"]
print("비:", len(rainy) / 100, " 흐릴 때 비:", len([d for d in cloudy if d[1] == "비"]) / len(cloudy),
      " 비 올 때 흐림:", round(len([d for d in rainy if d[0] == "흐림"]) / len(rainy), 3))

# 5. 분포에서 뽑기: 0과 1 사이 숫자를 구간에 넣는다
words, probs = ["파랗다", "흐리다", "맑다"], [0.6, 0.3, 0.1]
def pick():
    r, edge = random.random(), 0.0
    for w, p in zip(words, probs):
        edge += p
        if r < edge:
            return w
    return words[-1]
c = Counter(pick() for _ in range(10000))
print({w: c[w] / 10000 for w in words})
