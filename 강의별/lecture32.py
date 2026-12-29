"""32강 실습: PyTorch 학습 루프를 빈 화면에서 쓰기 (PyTorch, scikit-learn)"""
import copy
import torch
from torch import nn
from sklearn.datasets import load_digits

# 1. 텐서와 자동 미분: 30강의 손계산을 다시
a = torch.tensor([[1.0, 2.0, 3.0], [4.0, 5.0, 6.0]])
print("모양", tuple(a.shape), "종류", a.dtype)
w1 = torch.tensor(0.5, requires_grad=True)
w2 = torch.tensor(3.0, requires_grad=True)
for k in (1, 2):                             # 지우지 않고 두 번 부르면 쌓인다
    loss = (w2 * torch.relu(w1 * 2.0) - 4.0) ** 2
    loss.backward()
    print(k, "번째 backward 뒤 기울기", w1.grad.item(), w2.grad.item())

# 2. 데이터 준비
torch.manual_seed(0)
d = load_digits()
X = torch.tensor(d.data / 16, dtype=torch.float32)
y = torch.tensor(d.target)
idx = torch.randperm(len(X))
tr, va, te = idx[:1200], idx[1200:1500], idx[1500:]

# 3. 모델, 손실 함수, 옵티마이저
model = nn.Sequential(nn.Linear(64, 32), nn.ReLU(), nn.Linear(32, 10))
loss_fn = nn.CrossEntropyLoss()
opt = torch.optim.Adam(model.parameters(), lr=0.01)
with torch.no_grad():
    print("입력", tuple(X[tr[:32]].shape), "출력", tuple(model(X[tr[:32]]).shape),
          "배우기 전 손실", round(loss_fn(model(X[tr]), y[tr]).item(), 3))

# 4. 학습 루프
best, best_state = float("inf"), None
for epoch in range(1, 21):
    model.train()
    for b in tr[torch.randperm(len(tr))].split(32):
        pred = model(X[b])                   # 예측
        loss = loss_fn(pred, y[b])           # 손실
        opt.zero_grad()                      # 지난 기울기 지우기
        loss.backward()                      # 역전파
        opt.step()                           # 한 걸음
    model.eval()
    with torch.no_grad():
        val = loss_fn(model(X[va]), y[va]).item()
    if val < best:                           # 검증 손실이 가장 낮을 때를 보관
        best, best_state, best_epoch = val, copy.deepcopy(model.state_dict()), epoch

# 5. 가장 좋았던 때로 되돌리고 시험은 마지막에 한 번
model.load_state_dict(best_state)
model.eval()
with torch.no_grad():
    right = (model(X[te]).argmax(1) == y[te]).sum().item()
print("가장 좋은 에폭", best_epoch, "검증 손실", round(best, 3), "시험", right, "/", len(te), "=", round(right / len(te), 3))

# 6. 일부러 고장 내기: 다섯 번씩 돌린 평균
def run(seed, bug=None, epochs=20):
    torch.manual_seed(seed)
    i = torch.randperm(len(X))
    tr, te = i[:1200], i[1500:]
    m = nn.Sequential(nn.Linear(64, 32), nn.ReLU(), nn.Linear(32, 10))
    if bug == "소프트맥스 두 번":
        m.append(nn.Softmax(dim=1))
    o = torch.optim.Adam(m.parameters(), lr=1.0 if bug == "학습률 1" else 0.01)
    for _ in range(epochs):
        for b in tr[torch.randperm(1200)].split(32):
            loss = loss_fn(m(X[b]), y[b])
            if bug != "기울기 안 지움":
                o.zero_grad()
            loss.backward()
            if bug != "걸음 빠뜨림":
                o.step()
    with torch.no_grad():
        return loss_fn(m(X[tr]), y[tr]).item(), (m(X[te]).argmax(1) == y[te]).float().mean().item()

for bug in (None, "기울기 안 지움", "걸음 빠뜨림", "소프트맥스 두 번", "학습률 1"):
    r = [run(s, bug) for s in range(5)]
    print(bug or "정상", "훈련 손실", round(sum(a for a, _ in r) / 5, 3), "시험 정확도", round(sum(b for _, b in r) / 5, 3),
          [round(b, 3) for _, b in r])

# 7. 묶음 하나 외우기: 코드가 맞는지 보는 빠른 점검
torch.manual_seed(0)
m = nn.Sequential(nn.Linear(64, 32), nn.ReLU(), nn.Linear(32, 10))
o = torch.optim.Adam(m.parameters(), lr=0.01)
b = tr[:32]
for step in range(101):
    loss = loss_fn(m(X[b]), y[b])
    if step in (0, 20, 100):
        print(step, "걸음 뒤 손실", round(loss.item(), 4))
    o.zero_grad()
    loss.backward()
    o.step()
