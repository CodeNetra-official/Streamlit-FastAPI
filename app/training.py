import json
from typing import Any, Dict

import joblib
from sklearn.datasets import load_iris
from sklearn.metrics import accuracy_score
from sklearn.model_selection import train_test_split
from sklearn.tree import DecisionTreeClassifier

from app.config import METADATA_PATH, MODEL_DIR, MODEL_PATH


def train_and_save_model(random_state: int = 42) -> Dict[str, Any]:
    """Train a decision tree on the Iris dataset and persist the model."""
    iris = load_iris()
    x_train, x_test, y_train, y_test = train_test_split(
        iris.data,
        iris.target,
        test_size=0.2,
        random_state=random_state,
        stratify=iris.target,
    )

    model = DecisionTreeClassifier(max_depth=3, random_state=random_state)
    model.fit(x_train, y_train)

    predictions = model.predict(x_test)
    accuracy = float(accuracy_score(y_test, predictions))

    metadata: Dict[str, Any] = {
        "model_name": "DecisionTreeClassifier",
        "dataset": "sklearn.datasets.load_iris",
        "feature_names": list(iris.feature_names),
        "target_names": list(iris.target_names),
        "accuracy": accuracy,
        "random_state": random_state,
        "test_size": 0.2,
        "max_depth": 3,
    }

    MODEL_DIR.mkdir(parents=True, exist_ok=True)
    joblib.dump(model, MODEL_PATH)
    METADATA_PATH.write_text(json.dumps(metadata, indent=2), encoding="utf-8")
    return metadata


def ensure_model_exists() -> Dict[str, Any]:
    if MODEL_PATH.exists() and METADATA_PATH.exists():
        return json.loads(METADATA_PATH.read_text(encoding="utf-8"))
    return train_and_save_model()

