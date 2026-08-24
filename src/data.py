import numpy as np
from PIL import Image, ImageDraw

from src.config import CLASSES, IMAGE_SIZE, SEED


def _clip_box(x1, y1, x2, y2, size):
    x1 = int(np.clip(min(x1, x2), 0, size - 1))
    y1 = int(np.clip(min(y1, y2), 0, size - 1))
    x2 = int(np.clip(max(x1 + 4, x2), 1, size))
    y2 = int(np.clip(max(y1 + 4, y2), 1, size))
    return x1, y1, x2, y2


def _draw_shape(draw: ImageDraw.ImageDraw, cls: int, box, color):
    x1, y1, x2, y2 = box
    if CLASSES[cls] == "circle":
        draw.ellipse([x1, y1, x2, y2], fill=color)
    elif CLASSES[cls] == "square":
        draw.rectangle([x1, y1, x2, y2], fill=color)
    else:
        mx = (x1 + x2) // 2
        draw.polygon([(mx, y1), (x1, y2), (x2, y2)], fill=color)


def generate_scene(rng: np.random.Generator, size=IMAGE_SIZE):
    bg = tuple(int(v) for v in rng.integers(30, 80, size=3))
    img = Image.new("RGB", (size, size), bg)
    draw = ImageDraw.Draw(img)
    cls = int(rng.integers(0, 3))
    w = int(rng.integers(16, 36))
    h = int(rng.integers(16, 36))
    x1 = int(rng.integers(2, size - w - 2))
    y1 = int(rng.integers(2, size - h - 2))
    box = _clip_box(x1, y1, x1 + w, y1 + h, size)
    color = tuple(int(v) for v in rng.integers(140, 255, size=3))
    _draw_shape(draw, cls, box, color)
    arr = np.asarray(img, dtype="float32") / 255.0
    box_norm = np.array(box, dtype="float32") / float(size)
    return arr, cls, box_norm


def make_dataset(n: int, seed: int = SEED):
    rng = np.random.default_rng(seed)
    images = np.zeros((n, IMAGE_SIZE, IMAGE_SIZE, 3), dtype="float32")
    labels = np.zeros((n,), dtype="int32")
    boxes = np.zeros((n, 4), dtype="float32")
    for i in range(n):
        images[i], labels[i], boxes[i] = generate_scene(rng)
    return images, labels, boxes
