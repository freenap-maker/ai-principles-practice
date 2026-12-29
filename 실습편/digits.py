# 손글씨 숫자 맞히기 (31강, 32강)
import torch
from torch import nn
from sklearn.datasets import load_digits
import matplotlib.pyplot as plt

torch.manual_seed(0)
d = load_digits()
X = torch.tensor(d.data / 16, dtype=torch.float32)
y = torch.tensor(d.target)
idx = torch.randperm(len(X))
train, test = idx[:1500], idx[1500:]
print("전체", len(X), "훈련", len(train), "시험", len(test))

model = nn.Sequential(nn.Linear(64, 32), nn.ReLU(), nn.Linear(32, 10))
loss_fn = nn.CrossEntropyLoss()
opt = torch.optim.Adam(model.parameters(), lr=0.01)

for epoch in range(1, 11):
    for b in train[torch.randperm(len(train))].split(32):
        loss = loss_fn(model(X[b]), y[b])
        opt.zero_grad()
        loss.backward()
        opt.step()
    with torch.no_grad():
        print("에폭", epoch, "손실", round(loss_fn(model(X[train]), y[train]).item(), 3))

with torch.no_grad():
    pred = model(X[test]).argmax(1)
right = (pred == y[test]).sum().item()
print("시험", len(test), "장 중", right, "장 정답")

# 시험 그림 열 장과 모델의 답을 그림으로 저장
fig, ax = plt.subplots(2, 5)
for a, i, p in zip(ax.flat, test[:10], pred[:10]):
    a.imshow(d.images[i], cmap="gray_r")
    a.set_title(f"AI: {p.item()}")
    a.axis("off")
plt.savefig("digits.png")
print("digits.png 저장")
