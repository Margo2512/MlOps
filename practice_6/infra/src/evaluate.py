import json
import os
import torch
import pandas as pd
import yaml

from model import make_model

params = yaml.safe_load(open("params.yaml"))["train"]

df = pd.read_csv("data/prepared/test.csv")
x = torch.tensor(df[["x1", "x2"]].values, dtype=torch.float32)
y = torch.tensor(df["label"].values, dtype=torch.float32).unsqueeze(-1)

model = make_model(params["hidden"])
model.load_state_dict(torch.load("models/model.pt", map_location="cpu"))
model.eval()

with torch.no_grad():
    logits = model(x)
    probs = torch.sigmoid(logits)
    preds = (probs > 0.5).float()
    accuracy = (preds == y).float().mean().item()

os.makedirs(".", exist_ok=True)
with open("metrics.json", "w") as f:
    json.dump({"accuracy": round(accuracy, 4)}, f)

print(f"accuracy={accuracy:.4f}")