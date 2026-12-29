# 연필 값 AI (1강, 15강)
counts = [2, 4, 5]
reals = [600, 1200, 1500]

for w in [100, 200, 300, 400]:
    total = 0
    for i in range(3):
        gap = w * counts[i] - reals[i]
        total = total + abs(gap)
    print("손잡이", w, "손실", total)
