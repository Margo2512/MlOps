import os

os.environ["MLFLOW_DISABLE_AGENT_HINT"] = "1"

import sys

import mlflow
from sklearn.datasets import load_iris
from sklearn.linear_model import LogisticRegression
from sklearn.model_selection import train_test_split

mlflow.set_tracking_uri("http://localhost:5000")
mlflow.set_experiment("iris")

C = float(sys.argv[1]) if len(sys.argv) > 1 else 1.0

X, y = load_iris(return_X_y=True)
X_train, X_test, y_train, y_test = train_test_split(X, y, random_state=0)

with mlflow.start_run():
    model = LogisticRegression(C=C, max_iter=500).fit(X_train, y_train)
    accuracy = model.score(X_test, y_test)
    mlflow.log_param("C", C)
    mlflow.log_metric("accuracy", accuracy)
    info = mlflow.sklearn.log_model(
        model,
        name="model",
        registered_model_name="iris-model",
        input_example=X_test[:1],
    )

print(f"C={C} accuracy={accuracy:.3f}")
print("registered iris-model version", info.registered_model_version)