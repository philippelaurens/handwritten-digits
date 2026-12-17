import os
from pathlib import Path
from typing import Final
from pyprojroot import here

# La racine est détectée automatiquement grâce au pyproject.toml ou .git à la racine
BASE_DIR: Final[Path] = here()

MODELS_DIR: Final[Path] = BASE_DIR / "checkpoints"
MODEL_FILENAME = "cnn_baseline.keras"

BASE_TESTS_DIR = BASE_DIR / "tests" / "data"

# ---------------------------------------------------------------------------
# Ajouts pour le notebook CNN
# ---------------------------------------------------------------------------

# Dossiers
PROCESSED_DATA_DIR: Final[Path] = BASE_DIR / "data" / "processed"
FIGURES_DIR: Final[Path] = BASE_DIR / "reports" / "figures"

# Dataset MNIST
IMAGE_SIZE: Final[tuple[int, int]] = (28, 28)
IMAGE_CHANNELS: Final[int] = 1
NUM_CLASSES: Final[int] = 10
RANDOM_SEED: Final[int] = 42

# Entraînement
BATCH_SIZE: Final[int] = 128
EPOCHS: Final[int] = 20
PATIENCE: Final[int] = 4

# MLflow : la variable d'environnement est prioritaire, sinon base SQLite locale
MLFLOW_TRACKING_URI: Final[str] = os.getenv(
    "MLFLOW_TRACKING_URI",
    f"sqlite:///{BASE_DIR / 'mlflow.db'}",
)