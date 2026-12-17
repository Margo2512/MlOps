import os

os.environ["MLFLOW_DISABLE_AGENT_HINT"] = "1"

import sys

from mlflow import MlflowClient

client = MlflowClient("http://localhost:5000")
alias, version = sys.argv[1], sys.argv[2]

client.set_registered_model_alias("iris-model", alias, version)

model = client.get_registered_model("iris-model")
print("aliases:", model.aliases)