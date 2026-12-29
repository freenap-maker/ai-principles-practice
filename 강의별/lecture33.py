# 33강 실습: 같은 표를 세 모델로 (사이킷런 내장 유방 종양 데이터, 내려받기 없음)
import numpy as np
from sklearn.datasets import load_breast_cancer
from sklearn.ensemble import RandomForestClassifier
from sklearn.linear_model import LogisticRegression
from sklearn.metrics import confusion_matrix
from sklearn.model_selection import cross_val_score, train_test_split
from sklearn.pipeline import make_pipeline
from sklearn.preprocessing import StandardScaler
from sklearn.tree import DecisionTreeClassifier, export_text

d = load_breast_cancer()
X, y = d.data, 1 - d.target            # 악성을 1로 바꾼다 (원래는 0이 악성)
print("표 크기", X.shape, "악성", y.sum(), "양성", (y == 0).sum())
Xtr, Xte, ytr, yte = train_test_split(X, y, test_size=0.25, stratify=y, random_state=0)
print("훈련", len(ytr), "시험", len(yte), "시험 속 악성", yte.sum())

models = {
    "로지스틱 회귀": make_pipeline(StandardScaler(), LogisticRegression(max_iter=1000)),
    "결정 트리(깊이 3)": DecisionTreeClassifier(max_depth=3, random_state=0),
    "랜덤 포레스트": RandomForestClassifier(300, random_state=0),
}
print("\n[1] 훈련 데이터 안에서 5번 나누어 검증")
for name, m in models.items():
    s = cross_val_score(m, Xtr, ytr, cv=5)
    print(f"{name}: 평균 {s.mean():.3f}  최저 {s.min():.3f}  최고 {s.max():.3f}")

print("\n[2] 시험 데이터로 한 번 확인")
for name, m in models.items():
    p = m.fit(Xtr, ytr).predict(Xte)
    tn, fp, fn, tp = confusion_matrix(yte, p).ravel()
    print(f"{name}: 정확도 {(tp+tn)/len(yte):.3f}  정밀도 {tp/(tp+fp):.3f}  재현율 {tp/(tp+fn):.3f}  놓친 악성 {fn}  잘못 부른 양성 {fp}")

print("\n[3] 트리의 깊이와 과적합")
for k in (1, 2, 3, 5, None):
    t = DecisionTreeClassifier(max_depth=k, random_state=0)
    cv = cross_val_score(t, Xtr, ytr, cv=5).mean(); t.fit(Xtr, ytr)
    print(f"깊이 제한 {k}: 훈련 {t.score(Xtr, ytr):.3f}  검증 {cv:.3f}  실제 깊이 {t.get_depth()}  잎 {t.get_n_leaves()}")

print("\n[4] 깊이 2인 트리의 질문")
print(export_text(DecisionTreeClassifier(max_depth=2, random_state=0).fit(Xtr, ytr), feature_names=list(d.feature_names)))

print("[5] 로지스틱 회귀에서 크기가 큰 가중치 네 개")
w = models["로지스틱 회귀"][-1].coef_[0]
for i in np.argsort(-abs(w))[:4]:
    print(f"{d.feature_names[i]}: {w[i]:+.2f}")
