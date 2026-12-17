import os

os.environ["MLFLOW_DISABLE_AGENT_HINT"] = "1"

import sys

from mlflow import MlflowClient

client = MlflowClient("http://localhost:5000")
version, stage = sys.argv[1], sys.argv[2]

client.transition_model_version_stage("iris-model", version, stage)

for mv in client.search_model_versions("name='iris-model'"):
    print(f"version {mv.version}: stage = {mv.current_stage}")