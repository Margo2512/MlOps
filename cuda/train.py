import json
import os
from datetime import datetime, timezone

import joblib
from sklearn.datasets import load_iris
from sklearn.ensemble import RandomForestClassifier
from sklearn.model_selection import train_test_split

MODEL_DIR = os.getenv("MODEL_DIR", "/models")
VERSION = os.getenv("MODEL_VERSION", "v1")
N_ESTIMATORS = int(os.getenv("N_ESTIMATORS", "100"))

X, y = load_iris(return_X_y=True)
X_train, X_test, y_train, y_test = train_test_split(X, y, test_size=0.2, random_state=42)

print(f"Обучение {VERSION}: n_estimators={N_ESTIMATORS}")
model = RandomForestClassifier(n_estimators=N_ESTIMATORS, random_state=42)
model.fit(X_train, y_train)
accuracy = model.score(X_test, y_test)

out = os.path.join(MODEL_DIR, VERSION)
os.makedirs(out, exist_ok=True)
joblib.dump(model, os.path.join(out, "model.joblib"))
with open(os.path.join(out, "metadata.json"), "w") as f:
    json.dump(
        {
            "version": VERSION,
            "accuracy": accuracy,
            "n_estimators": N_ESTIMATORS,
            "trained_at": datetime.now(timezone.utc).isoformat(),
        },
        f,
        indent=2,
    )
print(f"Сохранено в {out}, accuracy={accuracy:.3f}")