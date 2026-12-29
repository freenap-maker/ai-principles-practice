# 16강 실습: 간식 조사표를 읽고 그림으로 그리기 (추가 설치 없이 실행됩니다)
import csv
import tempfile
from pathlib import Path

# 1. 조사표를 파일로 적어 둔다 (연습용으로 지어낸 자료)
text = """번호,간식,횟수,용돈
1,떡볶이,3,10
2,과일,2,8
3,과자,5,15
4,떡볶이,4,12
5,과자,6,18
6,빵,1,5
7,떡볶이,2,9
8,과자,30,14
9,과일,3,11
10,떡볶이,4,13
"""
folder = Path(tempfile.mkdtemp())  # 잠깐 쓰는 폴더를 만든다
file = folder / "snack.csv"
file.write_text(text, encoding="utf-8")

# 2. 파일을 읽어 줄마다 묶음으로 만든다
rows = list(csv.DictReader(open(file, encoding="utf-8")))
print("줄 수:", len(rows))
print("첫 줄의 간식:", rows[0]["간식"])

# 3. 횟수 칸을 숫자로 바꾸고 평균과 가장 큰 값을 본다
times = [int(r["횟수"]) for r in rows]
print("평균:", sum(times) / len(times), "가장 큰 값:", max(times))

# 4. 잘못 적은 값을 고친다 (다시 물어보니 3번이었다)
times[7] = 3
print("고친 뒤 평균:", sum(times) / len(times))

# 5. 간식 종류별로 센다
total = {}
for r in rows:
    name = r["간식"]
    total[name] = total.get(name, 0) + 1

# 6. 막대그래프: 네모를 사람 수만큼 찍는다
for name in total:
    print(name, "■" * total[name], total[name])

# 7. 산점도: 점마다 화면의 자리를 계산해 그림 파일로 저장한다
money = [int(r["용돈"]) for r in rows]
dots = ""
for x, y in zip(money, times):
    px = 20 * x + 40
    py = -40 * y + 300
    dots = dots + f'<circle cx="{px}" cy="{py}" r="6"/>'
axes = '<path d="M40 20 V300 H420" fill="none" stroke="black"/>'
picture = ('<svg xmlns="http://www.w3.org/2000/svg" width="440" height="320">'
           + axes + dots + "</svg>")
(folder / "scatter.svg").write_text(picture, encoding="utf-8")
print("첫 점의 자리:", 20 * money[0] + 40, -40 * times[0] + 300)
print("그림 파일:", folder / "scatter.svg")
