from encodings.punycode import T
import lightning as L
import mlflow
import mlflow.pytorch
import torch
import torch.nn as nn
from sklearn.datasets import load_digits
from sklearn.model_selection import train_test_split
from torch.utils.data import DataLoader, TensorDataset

import sys
sys.stdout.reconfigure(encoding='utf-8', errors='replace')
sys.stderr.reconfigure(encoding='utf-8', errors='replace')

mlflow.set_tracking_uri("http://127.0.0.1:5000")
mlflow.set_experiment("digits-autolog")
mlflow.pytorch.autolog()

def load_data():
    digits = load_digits()
    X = torch.tensor(digits.data / 16.0, dtype=torch.float32)
    y = torch.tensor(digits.target)
    X_train, X_test, y_train, y_test = train_test_split(X, y, test_size=0.2, random_state=42)
    train_loader = DataLoader(TensorDataset(X_train, y_train), batch_size=64, shuffle=True)
    test_loader = DataLoader(TensorDataset(X_test, y_test), batch_size=64)
    return train_loader, test_loader

class DigitsModel(L.LightningModule):
    def __init__(self, hidden, lr):
        super().__init__()
        self.lr = lr
        self.net = nn.Sequential(nn.Linear(64, hidden), nn.ReLU(), nn.Linear(hidden, 10))
        self.loss_fn = nn.CrossEntropyLoss()

    def forward(self, x):
        return self.net(x)

    def training_step(self, batch, batch_idx):
        x, y = batch
        loss = self.loss_fn(self(x), y)
        self.log("train_loss", loss, on_step=False, on_epoch=True)
        return loss

    def validation_step(self, batch, batch_idx):
        x, y = batch
        logits = self(x)
        self.log("val_loss", self.loss_fn(logits, y))
        self.log("val_accuracy", (logits.argmax(1) == y).float().mean())

    def configure_optimizers(self):
        return torch.optim.Adam(self.parameters(), lr=self.lr)


def train(lr, epochs, hidden):
    L.seed_everything(0)
    train_loader, test_loader = load_data()
    model = DigitsModel(hidden=hidden, lr=lr)
    trainer = L.Trainer(max_epochs=epochs, enable_progress_bar=False)

    with mlflow.start_run(run_name=f"lr={lr}, hidden={hidden}"):
        trainer.fit(model, train_loader, test_loader)

if __name__ == "__main__":
    train(lr=0.01, epochs=10, hidden=32)
    train(lr=0.1, epochs=10, hidden=64)
    train(lr=0.001, epochs=20, hidden=32)