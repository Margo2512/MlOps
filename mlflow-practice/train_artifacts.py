import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt
import mlflow
import mlflow.pytorch
import torch
import torch.nn as nn
from sklearn.datasets import load_digits
from sklearn.model_selection import train_test_split

import sys
sys.stdout.reconfigure(encoding='utf-8', errors='replace')
sys.stderr.reconfigure(encoding='utf-8', errors='replace')

mlflow.set_tracking_uri("http://127.0.0.1:5000")
mlflow.set_experiment("digits")

def load_data():
    digits = load_digits()
    X = torch.tensor(digits.data / 16.0, dtype=torch.float32)
    y = torch.tensor(digits.target)
    return train_test_split(X, y, test_size=0.2, random_state=42)

def make_model(hidden):
    return nn.Sequential(nn.Linear(64, hidden), nn.ReLU(), nn.Linear(hidden, 10))

def accuracy(model, X, y):
    with torch.no_grad():
        return (model(X).argmax(1) == y).float().mean().item()

def plot_loss(losses):
    fig, ax = plt.subplots(figsize=(6, 4))
    ax.plot(losses)
    ax.set_xlabel("epoch")
    ax.set_ylabel("train loss")
    ax.set_title("Обучение модели")
    return fig

def plot_predictions(model, X, y, n=12):
    with torch.no_grad():
        preds = model(X[:n]).argmax(1)
    fig, axes = plt.subplots(2, n // 2, figsize=(n, 4))
    for i, ax in enumerate(axes.flat):
        ax.imshow(X[i].reshape(8, 8), cmap="gray_r")
        correct = preds[i] == y[i]
        ax.set_title(f"модель: {preds[i].item()}", color="green" if correct else "red")
        ax.axis("off")
    return fig

def train(lr, epochs, hidden):
    torch.manual_seed(0)
    X_train, X_test, y_train, y_test = load_data()
    model = make_model(hidden)
    opt = torch.optim.Adam(model.parameters(), lr=lr)
    loss_fn = nn.CrossEntropyLoss()

    with mlflow.start_run(run_name=f"lr={lr}, hidden={hidden}"):
        mlflow.log_params({"lr": lr, "epochs": epochs, "hidden": hidden})

        losses = []
        for epoch in range(epochs):
            opt.zero_grad()
            loss = loss_fn(model(X_train), y_train)
            loss.backward()
            opt.step()
            losses.append(loss.item())
            # print(f"epoch {epoch}: loss={loss.item():.4f}")
            mlflow.log_metric("train_loss", loss.item(), step=epoch)

        acc = accuracy(model, X_test, y_test)
        mlflow.log_metric("test_accuracy", acc)

        fig = plot_loss(losses)
        fig.savefig("loss.png")
        plt.close(fig)
        mlflow.log_artifact("loss.png")

        fig = plot_predictions(model, X_test, y_test)
        mlflow.log_figure(fig, "predictions.png")
        plt.close(fig)

        mlflow.pytorch.log_model(model, name="model", input_example=X_test[:5].numpy(), serialization_format="pickle",)
        # mlflow.pytorch.log_model(model, name="model")

        # print("test accuracy:", acc)
        print(f"lr={lr}, hidden={hidden}: test accuracy = {acc:.3f}")
        # torch.save(model, f"model_lr{lr}_h{hidden}.pt")
        # return acc

if __name__ == "__main__":
    train(lr=0.01, epochs=30, hidden=32)
    train(lr=0.1, epochs=30, hidden=64)
    train(lr=0.001, epochs=100, hidden=32)