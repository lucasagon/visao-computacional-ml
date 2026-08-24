from pathlib import Path

SEED = 42
ROOT = Path(__file__).resolve().parents[1]
OUTPUTS = ROOT / "outputs"

IMAGE_SIZE = 64
N_TRAIN = 1200
N_TEST = 300
EPOCHS = 8
BATCH_SIZE = 32
CLASSES = ("circle", "square", "triangle")

METRICS_PATH = OUTPUTS / "metrics.json"
HISTORY_PLOT = OUTPUTS / "historico_treino.png"
SAMPLES_PLOT = OUTPUTS / "predicoes_bbox.png"
WEIGHTS_PATH = OUTPUTS / "detector.keras"
