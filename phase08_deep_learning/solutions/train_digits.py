"""Reproducible, resumable training script for the digits MLP (reference solution for 8.12).

python train_digits.py --run-dir runs/mlp_seed0 --epochs 10 --lr 1e-3 --seed 0
python train_digits.py --run-dir runs/mlp_seed0 --epochs 15 --resume     # continue to epoch 15
"""
import argparse
import json
import random
from pathlib import Path

import numpy as np
import torch
from sklearn.datasets import load_digits
from sklearn.model_selection import train_test_split
from torch import nn
from torch.utils.data import DataLoader, TensorDataset


def parse_args(argv=None):
    p = argparse.ArgumentParser(description="Train an MLP on scikit-learn digits.")
    p.add_argument("--run-dir", required=True)
    p.add_argument("--epochs", type=int, default=10)
    p.add_argument("--lr", type=float, default=1e-3)
    p.add_argument("--hidden", type=int, default=128)
    p.add_argument("--batch-size", type=int, default=64)
    p.add_argument("--seed", type=int, default=0)
    p.add_argument("--resume", action="store_true")
    return p.parse_args(argv)


def set_seed(seed: int) -> None:
    random.seed(seed)
    np.random.seed(seed)
    torch.manual_seed(seed)


def data(seed: int):
    X, y = load_digits(return_X_y=True)
    X = torch.tensor(X / 16.0, dtype=torch.float32)
    y = torch.tensor(y)
    tr, va = train_test_split(np.arange(len(y)), test_size=0.2, stratify=y, random_state=seed)
    return (X[tr], y[tr]), (X[va], y[va])


def make_model(hidden: int) -> nn.Module:
    return nn.Sequential(nn.Linear(64, hidden), nn.ReLU(), nn.Linear(hidden, hidden), nn.ReLU(), nn.Linear(hidden, 10))


def main(argv=None) -> int:
    args = parse_args(argv)
    run = Path(args.run_dir)
    run.mkdir(parents=True, exist_ok=True)
    set_seed(args.seed)
    (Xtr, ytr), (Xva, yva) = data(args.seed)
    model = make_model(args.hidden)
    opt = torch.optim.AdamW(model.parameters(), lr=args.lr)
    loss_fn = nn.CrossEntropyLoss()
    start_epoch, best_val = 0, float("inf")

    if args.resume and (run / "last.pt").exists():
        ckpt = torch.load(run / "last.pt", weights_only=False)
        model.load_state_dict(ckpt["model"])
        opt.load_state_dict(ckpt["optimizer"])
        start_epoch, best_val = ckpt["epoch"] + 1, ckpt["best_val"]
        torch.set_rng_state(ckpt["torch_rng"])
    else:
        (run / "metrics.jsonl").write_text("", encoding="utf-8")
    (run / "config.json").write_text(json.dumps(vars(args), indent=2), encoding="utf-8")

    for epoch in range(start_epoch, args.epochs):
        model.train()
        for xb, yb in DataLoader(TensorDataset(Xtr, ytr), batch_size=args.batch_size, shuffle=True):
            opt.zero_grad()
            loss_fn(model(xb), yb).backward()
            opt.step()
        model.eval()
        with torch.no_grad():
            val_logits = model(Xva)
            val_loss = loss_fn(val_logits, yva).item()
            val_acc = (val_logits.argmax(1) == yva).float().mean().item()
        record = {"epoch": epoch, "val_loss": round(val_loss, 6), "val_acc": round(val_acc, 6)}
        with open(run / "metrics.jsonl", "a", encoding="utf-8") as f:
            f.write(json.dumps(record) + "\n")
        if val_loss < best_val:
            best_val = val_loss
            torch.save(model.state_dict(), run / "best.pt")
        torch.save({"epoch": epoch, "model": model.state_dict(), "optimizer": opt.state_dict(),
                    "best_val": best_val, "torch_rng": torch.get_rng_state(), "config": vars(args)}, run / "last.pt")

    print(json.dumps({"best_val_loss": round(best_val, 6), "epochs_completed": args.epochs}))
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
