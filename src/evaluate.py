import json

from tensorflow import keras

from src.config import METRICS_PATH, N_TEST, SEED, WEIGHTS_PATH
from src.data import make_dataset
from src.plots import save_history, save_prediction_samples
from src.train import evaluate_numpy


def main():
    if not METRICS_PATH.exists() or not WEIGHTS_PATH.exists():
        raise SystemExit("Rode primeiro: python -m src.train")
    payload = json.loads(METRICS_PATH.read_text(encoding="utf-8"))
    model = keras.models.load_model(WEIGHTS_PATH)
    x_test, y_test, b_test = make_dataset(N_TEST, seed=SEED + 1)
    metrics = evaluate_numpy(model, x_test, y_test, b_test)
    save_history(payload["history"])
    save_prediction_samples(x_test, y_test, b_test, metrics["pred_cls"], metrics["pred_box"])
    print(
        f"acc={metrics['accuracy']:.4f} mean_iou={metrics['mean_iou']:.4f} "
        f"median_iou={metrics['median_iou']:.4f}"
    )


if __name__ == "__main__":
    main()
