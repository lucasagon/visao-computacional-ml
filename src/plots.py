import matplotlib.pyplot as plt
import numpy as np

from src.config import CLASSES, HISTORY_PLOT, IMAGE_SIZE, OUTPUTS, SAMPLES_PLOT


def save_history(history: dict):
    OUTPUTS.mkdir(parents=True, exist_ok=True)
    plt.figure(figsize=(8, 4.5))
    if "val_cls_accuracy" in history:
        plt.plot(history["val_cls_accuracy"], label="val acc classe")
    if "val_bbox_mae" in history:
        plt.plot(history["val_bbox_mae"], label="val MAE bbox")
    plt.xlabel("Epoca")
    plt.title("Treino do detector sintetico")
    plt.legend()
    plt.tight_layout()
    plt.savefig(HISTORY_PLOT, dpi=120)
    plt.close()


def _rect(ax, box, color, label=None):
    x1, y1, x2, y2 = box * IMAGE_SIZE
    ax.add_patch(
        plt.Rectangle(
            (x1, y1),
            x2 - x1,
            y2 - y1,
            fill=False,
            edgecolor=color,
            linewidth=1.5,
            label=label,
        )
    )


def save_prediction_samples(images, labels, boxes, pred_cls, pred_box, n=8):
    OUTPUTS.mkdir(parents=True, exist_ok=True)
    fig, axes = plt.subplots(2, 4, figsize=(10, 5))
    axes = axes.ravel()
    for i, ax in enumerate(axes):
        ax.imshow(images[i])
        _rect(ax, boxes[i], "lime", "gt" if i == 0 else None)
        _rect(ax, pred_box[i], "red", "pred" if i == 0 else None)
        ax.set_title(
            f"gt {CLASSES[int(labels[i])]} / pred {CLASSES[int(pred_cls[i])]}"
        )
        ax.axis("off")
    handles, labels_leg = axes[0].get_legend_handles_labels()
    if handles:
        fig.legend(handles, labels_leg, loc="upper right")
    fig.tight_layout()
    fig.savefig(SAMPLES_PLOT, dpi=120)
    plt.close(fig)
