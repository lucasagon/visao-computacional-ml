from tensorflow import keras
from tensorflow.keras import layers

from src.config import IMAGE_SIZE, SEED


def build_detector() -> keras.Model:
    keras.utils.set_random_seed(SEED)
    inputs = keras.Input(shape=(IMAGE_SIZE, IMAGE_SIZE, 3))
    x = layers.Conv2D(16, 3, padding="same", activation="relu")(inputs)
    x = layers.MaxPool2D()(x)
    x = layers.Conv2D(32, 3, padding="same", activation="relu")(x)
    x = layers.MaxPool2D()(x)
    x = layers.Conv2D(64, 3, padding="same", activation="relu")(x)
    x = layers.MaxPool2D()(x)
    x = layers.Flatten()(x)
    x = layers.Dense(64, activation="relu")(x)
    cls = layers.Dense(3, activation="softmax", name="cls")(x)
    bbox = layers.Dense(4, activation="sigmoid", name="bbox")(x)
    model = keras.Model(inputs, [cls, bbox], name="shape_detector")
    model.compile(
        optimizer=keras.optimizers.Adam(1e-3),
        loss={"cls": "sparse_categorical_crossentropy", "bbox": "mse"},
        loss_weights={"cls": 1.0, "bbox": 4.0},
        metrics={"cls": "accuracy", "bbox": "mae"},
    )
    return model
