import pandas as pd
from sklearn.model_selection import train_test_split
from sklearn.linear_model import LogisticRegression
from sklearn.ensemble import RandomForestClassifier
from sklearn.metrics import precision_score, recall_score, confusion_matrix

FEATURES = ["files_changed", "lines_changed", "deps_updated", "test_duration_trend", "author_recent_commits"]
df = pd.read_csv("ml/build_history.csv")
X = df[FEATURES]
y = df["failed"]
X_train, X_test, y_train, y_test = train_test_split(X, y, test_size=0.25, random_state=42)
lr = LogisticRegression(max_iter=1000).fit(X_train, y_train)
rf = RandomForestClassifier(random_state=42).fit(X_train, y_train)
for name, model in [("Logistic Regression", lr), ("Random Forest", rf)]:
    y_pred = model.predict(X_test)
    tn, fp, fn, tp = confusion_matrix(y_test, y_pred).ravel()
    far = fp / (fp + tn) if (fp + tn) > 0 else 0
    print(f"{name}: precision={precision_score(y_test, y_pred, zero_division=0):.3f} recall={recall_score(y_test, y_pred, zero_division=0):.3f} false_alarm_rate={far:.3f}")