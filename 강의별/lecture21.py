# 21강 실습: 스팸 메일 가려내기 (추가 설치 없이 실행됩니다)
# 연습용으로 지어낸 기록: 광고 낱말 수 -> (전체 메일 수, 그중 스팸 수)
record = {0: (20, 1), 1: (10, 3), 2: (10, 8), 3: (20, 19)}


def spam_chance(ad_words):
    total, spam = record[ad_words]
    return spam / total


for n in [0, 1, 2, 3]:
    print("광고 낱말", n, "개 -> 스팸 확률", spam_chance(n))

# 시험용 메일 10통: (광고 낱말 수, 정답. 1은 스팸, 0은 보통)
tests = [(0, 0), (0, 0), (1, 0), (2, 1), (3, 1),
         (1, 1), (2, 0), (0, 0), (3, 1), (2, 1)]

for line in [0.25, 0.5, 0.9]:
    right = 0
    missed = 0    # 놓친 스팸
    blocked = 0   # 잘못 막은 보통 메일
    for ad_words, answer in tests:
        if spam_chance(ad_words) >= line:
            guess = 1
        else:
            guess = 0
        if guess == answer:
            right = right + 1
        elif answer == 1:
            missed = missed + 1
        else:
            blocked = blocked + 1
    print("문턱값", line, "정확도", right / len(tests),
          "놓침", missed, "잘못 막음", blocked)
