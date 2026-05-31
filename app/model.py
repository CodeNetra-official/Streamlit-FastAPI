import json
from functools import lru_cache
from typing import Any, Dict, List

import joblib

from app.config import METADATA_PATH, MODEL_PATH
from app.training import ensure_model_exists


@lru_cache(maxsize=1)
def load_artifacts() -> Dict[str, Any]:
    ensure_model_exists()
    model = joblib.load(MODEL_PATH)
    metadata = json.loads(METADATA_PATH.read_text(encoding="utf-8"))
    return {"model": model, "metadata": metadata}


def predict_iris(features: List[float]) -> Dict[str, Any]:
    artifacts = load_artifacts()
    model = artifacts["model"]
    metadata = artifacts["metadata"]

    predicted_id = int(model.predict([features])[0])
    probabilities = model.predict_proba([features])[0]
    class_names = metadata["target_names"]

    return {
        "predicted_class_id": predicted_id,
        "predicted_class": class_names[predicted_id],
        "probabilities": {
            class_name: float(probabilities[index])
            for index, class_name in enumerate(class_names)
        },
        "model_accuracy": float(metadata["accuracy"]),
        "model_metadata": metadata,
    }

