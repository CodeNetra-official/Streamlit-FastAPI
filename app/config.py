from pathlib import Path

PROJECT_ROOT = Path(__file__).resolve().parents[1]
DATA_DIR = PROJECT_ROOT / "data"
MODEL_DIR = PROJECT_ROOT / "models"

DATABASE_PATH = DATA_DIR / "iris_experiments.db"
MODEL_PATH = MODEL_DIR / "iris_decision_tree.joblib"
METADATA_PATH = MODEL_DIR / "iris_decision_tree_metadata.json"

