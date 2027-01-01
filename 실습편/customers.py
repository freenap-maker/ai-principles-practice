# 실습편 2: 고객을 묶고 그림으로 확인하기 (34강)
import numpy as np
import matplotlib.pyplot as plt
from sklearn.cluster import KMeans
from sklearn.preprocessing import StandardScaler

K = 3            # 묶음의 수
SCALE = True     # 눈금을 맞출까

# 가상의 고객 300명: 방문 횟수, 한 달에 쓴 돈(원)
rng = np.random.default_rng(0)
a = rng.normal((3, 200000), (1, 50000), (100, 2))
b = rng.normal((15, 80000), (2, 20000), (100, 2))
c = rng.normal((16, 300000), (2, 50000), (100, 2))
data = np.vstack([a, b, c])

ready = StandardScaler().fit_transform(data) if SCALE else data
model = KMeans(K, n_init=10, random_state=0)
group = model.fit_predict(ready)

for k in range(K):
    one = data[group == k]
    visit, money = one.mean(axis=0)
    print(f"묶음 {k + 1}: {len(one)}명, 방문 {visit:.1f}번, 쓴 돈 {money:.0f}원")
print("거리 제곱의 합", round(model.inertia_, 1))

plt.scatter(data[:, 0], data[:, 1], c=group)
plt.xlabel("visits")
plt.ylabel("money")
plt.tight_layout()
plt.savefig("customers.png")
