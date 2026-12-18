import json
import os

import joblib
from fastapi import FastAPI
from pydantic import BaseModel

MODEL_PATH = os.getenv("MODEL_PATH", "/models/v1")
model = joblib.load(os.path.join(MODEL_PATH, "model.joblib"))
with open(os.path.join(MODEL_PATH, "metadata.json")) as f:
    metadata = json.load(f)

CLASSES = ["setosa", "versicolor", "virginica"]
app = FastAPI()

class Features(BaseModel):
    features: list[float]

@app.get("/health")
def health():
    return {"status": "ok", "model": metadata}

@app.post("/predict")
def predict(x: Features):
    pred = int(model.predict([x.features])[0])
    return {"class": CLASSES[pred], "model_version": metadata["version"]}