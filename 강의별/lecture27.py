"""27강 실습: 내적으로 취향이 닮은 친구 찾기 (파이썬만 있으면 됩니다)"""
import math

def dot(a, b):                       # 같은 자리끼리 곱해서 모두 더하기
    return sum(x * y for x, y in zip(a, b))

def length(a):                       # 벡터의 길이: 자기 자신과의 내적에 제곱근
    return math.sqrt(dot(a, a))

# 액션, 음악, 공포, 만화를 −2(아주 싫음) ~ 2(아주 좋음)로 매긴 점수
me = [2, 1, -2, 0]
friends = {"민준": [2, 0, -1, 1], "서연": [-1, 2, 2, 0], "지우": [1, 1, -1, 0], "하준": [0, 0, 0, 2]}

print("이름  내적  길이로 나눈 값")
for name, v in sorted(friends.items(), key=lambda kv: -dot(me, kv[1])):
    print(name, dot(me, v), round(dot(me, v) / (length(me) * length(v)), 3))

# 뉴런의 계산도 내적이다
x, w, b = [3, 6], [0.8, 0.5], -3
print("뉴런:", round(dot(x, w) + b, 2))

# 무늬 찾기: 3×3 그림 두 장과 세로줄 무늬 (밝은 칸 1, 어두운 칸 −1)
stripe = [-1, 1, -1, -1, 1, -1, -1, 1, -1]
near = [-1, 1, -1, -1, 1, -1, 1, 1, -1]
row = [-1, -1, -1, 1, 1, 1, -1, -1, -1]
print("무늬 점수:", dot(stripe, stripe), dot(stripe, near), dot(stripe, row))
