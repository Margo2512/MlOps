import os

os.environ["MLFLOW_DISABLE_AGENT_HINT"] = "1"

import sys

import mlflow
import numpy as np

mlflow.set_tracking_uri("http://localhost:5000")
uri = sys.argv[1]

model = mlflow.pyfunc.load_model(uri)
print("loaded:", uri)
print("run id:", model.metadata.run_id)

flower = np.array([[6.1, 2.8, 4.7, 1.2]])
names = ["setosa", "versicolor", "virginica"]
print("prediction:", names[model.predict(flower)[0]])