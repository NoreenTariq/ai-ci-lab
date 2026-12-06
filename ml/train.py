import pandas as pd
from sklearn.model_selection import train_test_split
from sklearn.linear_model import LogisticRegression
from sklearn.ensemble import RandomForestClassifier
from sklearn.metrics import precision_score, recall_score, confusion_matrix

df = pd.read_csv("ml/build_history.csv")
X = df[["files_changed","lines_changed","deps_updated","test_duration_trend","author_recent_commits"]]
y = df["failed"]

X_train, X_test, y_train, y_test = train_test_split(X, y, test_size=0.25, random_state=42, stratify=y)

for name, model in [("logreg", LogisticRegression(max_iter=1000)),
                    ("forest", RandomForestClassifier(n_estimators=200, random_state=42))]:
    model.fit(X_train, y_train)
    pred = model.predict(X_test)
    prec = precision_score(y_test, pred, zero_division=0)
    rec = recall_score(y_test, pred, zero_division=0)
    cm = confusion_matrix(y_test, pred)
    print(f"{name}: precision={prec:.2f} recall={rec:.2f}")
    print(f"  Confusion Matrix [[TN FP],[FN TP]] = {cm.tolist()}")
    print(f"  False Alarm Rate (FP / all predicted fail) = {1-prec:.2f}")