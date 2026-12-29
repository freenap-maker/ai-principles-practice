# 22강 실습: 정밀도와 재현율 (추가 설치 없이 실행됩니다)


def report(name, hit, false_alarm, miss, calm):
    """hit 찾음, false_alarm 헛경보, miss 놓침, calm 맞게 넘어감"""
    everyone = hit + false_alarm + miss + calm
    accuracy = (hit + calm) / everyone
    recall = hit / (hit + miss)
    if hit + false_alarm == 0:
        precision = None  # 한 번도 경보를 안 울리면 계산할 수 없다
        f1 = 0
    else:
        precision = hit / (hit + false_alarm)
        f1 = 2 * precision * recall / (precision + recall)
    shown = "없음" if precision is None else round(precision, 3)
    print(name, "정확도", accuracy, "정밀도", shown,
          "재현율", recall, "F1", round(f1, 3))


# 1,000명 중 환자 10명 (연습용으로 정한 숫자)
report("모두 건강", 0, 0, 10, 990)
report("보통 문턱값", 8, 50, 2, 940)
report("엄격한 문턱값", 5, 5, 5, 985)
report("느슨한 문턱값", 10, 200, 0, 790)

# 21강 스팸 메일 10통
report("스팸 0.25", 5, 2, 0, 3)
report("스팸 0.5", 4, 1, 1, 4)
report("스팸 0.9", 2, 0, 3, 5)
