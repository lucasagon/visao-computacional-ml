from __future__ import annotations

import argparse
import json

import numpy as np

from src.config import (
    BATCH_SIZE,
    EPOCHS,
    METRICS_PATH,
    N_TEST,
    N_TRAIN,
    OUTPUTS,
    SEED,
    WEIGHTS_PATH,
)
from src.data import make_dataset
from src.model import build_detector
from src.plots import save_history, save_prediction_samples


def iou(box_a, box_b):
    ax1, ay1, ax2, ay2 = box_a
    bx1, by1, bx2, by2 = box_b
    ix1, iy1 = max(ax1, bx1), max(ay1, by1)
    ix2, iy2 = min(ax2, bx2), min(ay2, by2)
    inter = max(0.0, ix2 - ix1) * max(0.0, iy2 - iy1)
    area_a = max(0.0, ax2 - ax1) * max(0.0, ay2 - ay1)
    area_b = max(0.0, bx2 - bx1) * max(0.0, by2 - by1)
    union = area_a + area_b - inter
    if union <= 0:
        return 0.0
    return float(inter / union)


def evaluate_numpy(model, images, labels, boxes):
    pred_cls, pred_box = model.predict(images, verbose=0)
    y_hat = pred_cls.argmax(axis=1)
    acc = float(np.mean(y_hat == labels))
    ious = [iou(pb, gb) for pb, gb in zip(pred_box, boxes)]
    return {
        "accuracy": acc,
        "mean_iou": float(np.mean(ious)),
        "median_iou": float(np.median(ious)),
        "pred_cls": y_hat,
        "pred_box": pred_box,
    }


def run(epochs: int, n_train: int, n_test: int):
    OUTPUTS.mkdir(parents=True, exist_ok=True)
    x_train, y_train, b_train = make_dataset(n_train, seed=SEED)
    x_test, y_test, b_test = make_dataset(n_test, seed=SEED + 1)
    model = build_detector()
    hist = model.fit(
        x_train,
        {"cls": y_train, "bbox": b_train},
        validation_split=0.15,
        epochs=epochs,
        batch_size=BATCH_SIZE,
        verbose=2,
    )
    model.save(WEIGHTS_PATH)
    metrics = evaluate_numpy(model, x_test, y_test, b_test)
    payload = {
        "task": "classificacao de forma + regressao de bounding box",
        "n_train": n_train,
        "n_test": n_test,
        "epochs": epochs,
        "seed": SEED,
        "test_accuracy": metrics["accuracy"],
        "test_mean_iou": metrics["mean_iou"],
        "test_median_iou": metrics["median_iou"],
        "history": {k: [float(v) for v in vals] for k, vals in hist.history.items()},
    }
    METRICS_PATH.write_text(json.dumps(payload, indent=2), encoding="utf-8")
    save_history(payload["history"])
    save_prediction_samples(x_test, y_test, b_test, metrics["pred_cls"], metrics["pred_box"])
    print(
        json.dumps(
            {
                "test_accuracy": payload["test_accuracy"],
                "test_mean_iou": payload["test_mean_iou"],
                "weights": str(WEIGHTS_PATH),
            },
            indent=2,
        )
    )
    return payload


def main():
    parser = argparse.ArgumentParser()
    parser.add_argument("--epochs", type=int, default=EPOCHS)
    parser.add_argument("--n-train", type=int, default=N_TRAIN)
    parser.add_argument("--n-test", type=int, default=N_TEST)
    args = parser.parse_args()
    run(args.epochs, args.n_train, args.n_test)


if __name__ == "__main__":
    main()
