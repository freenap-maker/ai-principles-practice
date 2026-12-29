"""31강 실습: 소프트맥스 계산, 숫자 분류기, 작은 CNN과 비교 (PyTorch, scikit-learn)"""
import math
import torch
from torch import nn
from sklearn.datasets import load_digits

# 1. 소프트맥스를 손으로
scores = [2.0, 1.0, 0.1]
exps = [math.exp(s) for s in scores]
probs = [e / sum(exps) for e in exps]
print("확률", [round(p, 3) for p in probs], "벌점", [round(-math.log(p), 3) for p in probs])

# 2. 손글씨 숫자 1,797장 (8×8칸, 밝기 0~16)
d = load_digits()
X = torch.tensor(d.data / 16, dtype=torch.float32)
y = torch.tensor(d.target)
loss_fn = nn.CrossEntropyLoss()              # 소프트맥스 + 교차 엔트로피

def mlp(n=32):
    return nn.Sequential(nn.Linear(64, n), nn.ReLU(), nn.Linear(n, 10))

def cnn():
    return nn.Sequential(nn.Unflatten(1, (1, 8, 8)), nn.Conv2d(1, 8, 3, padding=1), nn.ReLU(),
                         nn.MaxPool2d(2), nn.Flatten(), nn.Linear(128, 10))

adam = lambda p: torch.optim.Adam(p, lr=0.01)
sgd = lambda p: torch.optim.SGD(p, lr=0.1)

def train(make, seed, opt=adam, epochs=20, size=32, n_train=1200):
    torch.manual_seed(seed)                  # 우연을 고정해 다시 해도 같은 결과
    idx = torch.randperm(len(X))
    tr, va, te = idx[:n_train], idx[1200:1500], idx[1500:]
    model = make()
    o = opt(model.parameters())
    curve = []
    for _ in range(epochs):
        for b in tr[torch.randperm(len(tr))].split(size):
            loss = loss_fn(model(X[b]), y[b])
            o.zero_grad()
            loss.backward()
            o.step()
        with torch.no_grad():
            curve.append((loss_fn(model(X[tr]), y[tr]).item(), loss_fn(model(X[va]), y[va]).item()))
    with torch.no_grad():
        right = (model(X[te]).argmax(1) == y[te]).sum().item()
    return right, curve, sum(p.numel() for p in model.parameters())

# 3. 숫자 분류기의 학습 곡선과 시험
right, curve, _ = train(mlp, 0)
for e in (1, 5, 10, 13, 20):
    print(e, "에폭 훈련", round(curve[e - 1][0], 3), "검증", round(curve[e - 1][1], 3))
print("시험", right, "/ 297 =", round(right / 297, 3))

# 4. 다섯 번씩 돌려 비교
def five(name, make, **kw):
    runs = [train(make, s, **kw) for s in range(5)]
    acc = [r[0] / 297 for r in runs]
    print(name, "파라미터", runs[0][2], "정확도", [round(a, 3) for a in acc], "평균", round(sum(acc) / 5, 3))

five("보통 신경망", mlp)
five("작은 CNN", cnn)
five("전체를 보고 한 걸음, 5에폭", mlp, opt=sgd, epochs=5, size=1200)
five("32장씩 보고 한 걸음, 5에폭", mlp, opt=sgd, epochs=5, size=32)

# 5. 일부러 과적합: 훈련 100장, 은닉 뉴런 256개, 200에폭
_, curve, k = train(lambda: mlp(256), 0, epochs=200, n_train=100)
val = [v for _, v in curve]
best = val.index(min(val))
print("파라미터", k, "검증 최저", best + 1, "에폭", round(val[best], 3), "/ 200에폭 훈련", round(curve[-1][0], 5), "검증", round(val[-1], 3))
