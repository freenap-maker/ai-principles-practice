# 24강 실습: 글을 조각내고 좌표에 놓기 (추가 설치 없이 실행됩니다)

# 1. 자주 붙어 나오는 짝을 찾아 합치기
words = [list("하늘이"), list("하늘은"), list("하늘을"),
         list("바다는"), list("바다가")]


def count_pairs(words):
    pairs = {}
    for word in words:
        for i in range(len(word) - 1):
            pair = (word[i], word[i + 1])
            pairs[pair] = pairs.get(pair, 0) + 1
    return pairs


def merge(word, pair):
    result = []
    i = 0
    while i < len(word):
        if i + 1 < len(word) and (word[i], word[i + 1]) == pair:
            result.append(word[i] + word[i + 1])
            i = i + 2
        else:
            result.append(word[i])
            i = i + 1
    return result


print("처음 조각 수", sum(len(w) for w in words))
for step in range(2):
    pairs = count_pairs(words)
    top = max(pairs, key=pairs.get)
    print("가장 많은 짝", top, pairs[top], "번")
    words = [merge(w, top) for w in words]
    print("남은 조각 수", sum(len(w) for w in words), words)

# 2. 낱말을 좌표에 놓고 거리 재기: (단맛, 뜨거움)
place = {"아이스크림": (9, -9), "팥빙수": (8, -8), "호빵": (6, 7),
         "라면": (-4, 9), "국밥": (-6, 8), "냉면": (-2, -7)}


def distance(p, q):
    return abs(p[0] - q[0]) + abs(p[1] - q[1])


for name in place:
    others = [o for o in place if o != name]
    near = min(others, key=lambda o: distance(place[name], place[o]))
    print(name, "→", near, distance(place[name], place[near]))
