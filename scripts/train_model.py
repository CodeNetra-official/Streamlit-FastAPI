import sys
from pathlib import Path

PROJECT_ROOT = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(PROJECT_ROOT))

from app.training import train_and_save_model


if __name__ == "__main__":
    metadata = train_and_save_model()
    print("Model trained and saved.")
    print(f"Accuracy: {metadata['accuracy']:.4f}")
    print("Features:", ", ".join(metadata["feature_names"]))
    print("Classes:", ", ".join(metadata["target_names"]))
