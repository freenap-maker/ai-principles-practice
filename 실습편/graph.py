# 손실 골짜기를 그림으로 (1강)
import matplotlib.pyplot as plt

counts = [2, 4, 5]
reals = [600, 1200, 1500]
ws = list(range(0, 601, 50))
losses = []
for w in ws:
    total = 0
    for i in range(3):
        total = total + abs(w * counts[i] - reals[i])
    losses.append(total)

print("가장 작은 손실", min(losses))
plt.plot(ws, losses, marker="o")
plt.xlabel("w")
plt.ylabel("loss")
plt.savefig("graph.png")
print("graph.png 저장")
