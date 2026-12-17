import os
from pathlib import Path

os.environ["TF_CPP_MIN_LOG_LEVEL"] = "3"

import keras

model = keras.applications.MobileNetV2(weights="imagenet")

print(f"weights in model: {model.count_params():,}")
print("input shape:", model.input_shape)

out_dir = Path(__file__).resolve().parent / "models" / "tf_saved_model"
out_dir.parent.mkdir(parents=True, exist_ok=True)

model.export(str(out_dir), verbose=False)
# model.export(r"C:\Users\user\Desktop\Rita\tf_saved_model", verbose=False)
print(f"saved {out_dir}")