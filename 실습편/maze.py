# 실습편 2: 미로를 스스로 익히기 (35강)
import numpy as np

EXPLORE = 0.1    # 탐험 비율
GAMES = 500      # 연습할 판 수
MAZE = ["S..X",
        ".#..",
        "...X",
        "X..G"]
MOVES = [(-1, 0), (1, 0), (0, -1), (0, 1)]
ARROWS = "↑↓←→"

def step(s, a):
    r, c = s[0] + MOVES[a][0], s[1] + MOVES[a][1]
    if not (0 <= r < 4 and 0 <= c < 4) or MAZE[r][c] == "#":
        r, c = s
    cell = MAZE[r][c]
    return (r, c), {"G": 10, "X": -10}.get(cell, -1), cell in "GX"

rng = np.random.default_rng(0)
Q = np.zeros((4, 4, 4))
scores = []
for game in range(GAMES):
    s, total = (0, 0), 0
    for _ in range(50):
        if rng.random() < EXPLORE:
            a = rng.integers(4)
        else:
            a = rng.choice(np.flatnonzero(Q[s] == Q[s].max()))
        s2, reward, done = step(s, a)
        target = reward if done else reward + 0.9 * Q[s2].max()
        Q[s][a] += 0.5 * (target - Q[s][a])
        s, total = s2, total + reward
        if done:
            break
    scores.append(total)

print("처음 20판 평균", np.mean(scores[:20]).round(2))
print("마지막 100판 평균", np.mean(scores[-100:]).round(2))
for r in range(4):
    print(" ".join(MAZE[r][c] if MAZE[r][c] in "#XG" else ARROWS[Q[r, c].argmax()] for c in range(4)))
