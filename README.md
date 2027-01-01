# AI 원리 강의 실습 코드

유튜브 'AI 원리 강의'에서 쓰는 파이썬 실습 코드입니다.

- 처음부터 순서대로 보기: https://www.youtube.com/playlist?list=PLL8rOPaIUE3M
- 확인한 환경: Python 3.14, Python 3.15 (2026년 12월 기준)

## 내려받기

이 페이지 위쪽의 초록색 `Code` 버튼을 누르고 `Download ZIP`을 고릅니다. 압축을 풀고, VS Code에서 그 폴더를 엽니다.

파일 하나만 필요하면 그 파일을 열어 내용을 복사한 뒤, 내 폴더에 같은 이름의 파일을 만들어 붙여 넣으셔도 됩니다.

## 실습편

| 파일 | 하는 일 | 필요한 라이브러리 |
|---|---|---|
| `실습편/hello.py` | 첫 코드 실행하기 | 없음 |
| `실습편/pencil.py` | 연필 값 AI, 손잡이마다 손실 구하기 | 없음 |
| `실습편/graph.py` | 손실 골짜기를 그림으로 저장하기 | matplotlib |
| `실습편/digits.py` | 손글씨 숫자를 맞히는 신경망 학습시키기 | matplotlib, scikit-learn, torch |
| `실습편/customers.py` | 실습편 2. 비슷한 고객끼리 묶고 그림으로 저장하기 | numpy, matplotlib, scikit-learn |
| `실습편/maze.py` | 실습편 2. 미로의 길을 스스로 익히기 | numpy |

## 강의별 코드

`강의별/lecture15.py`부터 `강의별/lecture33.py`까지 있습니다. 파일 이름의 숫자가 강의 번호입니다.

- 15강 ~ 30강: 파이썬만 있으면 실행됩니다.
- 31강, 32강: scikit-learn, torch
- 33강: scikit-learn

## 라이브러리 설치

공부할 폴더를 VS Code로 열고, 터미널에서 가상환경을 먼저 만듭니다.

윈도우

```
py -m venv .venv
```

맥

```
python3 -m venv .venv
```

새 환경을 선택하겠느냐는 알림이 뜨면 `예`를 누릅니다. 알림을 놓쳤다면 VS Code를 껐다가 다시 엽니다. 새 터미널을 열어 줄 앞에 `(.venv)`가 보이면 한 줄을 더 적습니다.

```
python -m pip install numpy matplotlib scikit-learn torch
```

## 막혔을 때

1. 고친 뒤 저장했는지 봅니다.
2. 지금 연 파일이 실행하려는 파일인지 봅니다.
3. `ModuleNotFoundError`가 나오면 보관함(`.venv`)에 설치했는지 확인하고, VS Code를 껐다가 다시 엽니다.
4. 줄 앞의 빈칸이 나란한지 봅니다.
5. 파일 이름이 `torch.py`처럼 라이브러리와 같지 않은지 봅니다.

숫자는 컴퓨터에 따라 조금 다를 수 있습니다.
