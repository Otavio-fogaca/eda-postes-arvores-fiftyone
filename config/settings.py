import os
from pathlib import Path

from dotenv import load_dotenv

ROOT_DIR = Path(__file__).resolve().parent.parent
load_dotenv(ROOT_DIR / ".env")

DATASET_NAME = os.getenv("DATASET_NAME", "imagens")
DATASET_DIR_VALUE = os.getenv("DATASET_DIR")
DATASET_DIR = (
    Path(DATASET_DIR_VALUE).expanduser()
    if DATASET_DIR_VALUE
    else None
)

DEFAULT_SAMPLE_SIZE = 100
RANDOM_SEED = 42
