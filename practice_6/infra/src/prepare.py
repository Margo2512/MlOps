import os
import yaml
import pandas as pd
from sklearn.model_selection import train_test_split

p = yaml.safe_load(open("params.yaml"))["prepare"]

df = pd.read_csv("data/raw.csv")
train_df, test_df = train_test_split(
    df, test_size=p["test_size"], random_state=p["random_state"],
    stratify=df["label"]
)
os.makedirs("data/prepared", exist_ok=True)
train_df.to_csv("data/prepared/train.csv", index=False)
test_df.to_csv("data/prepared/test.csv", index=False)