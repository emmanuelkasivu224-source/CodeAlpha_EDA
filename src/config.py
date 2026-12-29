"""Project-wide paths and constants (single source of truth)."""
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]

DATA_RAW = ROOT / "data" / "raw"
DATA_PROCESSED = ROOT / "data" / "processed"
FIGURES = ROOT / "figures"
OUTPUTS = ROOT / "outputs"

# Fixed seed so every run of the notebook gives identical numbers.
RANDOM_STATE = 42
