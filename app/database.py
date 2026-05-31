import sqlite3
from datetime import datetime, timezone
from typing import Any, Dict, List

from app.config import DATA_DIR, DATABASE_PATH


CREATE_EXPERIMENTS_TABLE = """
CREATE TABLE IF NOT EXISTS experiments (
    id INTEGER PRIMARY KEY AUTOINCREMENT,
    experiment_name TEXT NOT NULL,
    sepal_length REAL NOT NULL,
    sepal_width REAL NOT NULL,
    petal_length REAL NOT NULL,
    petal_width REAL NOT NULL,
    predicted_class TEXT NOT NULL,
    predicted_class_id INTEGER NOT NULL,
    probability_setosa REAL NOT NULL,
    probability_versicolor REAL NOT NULL,
    probability_virginica REAL NOT NULL,
    addon TEXT,
    model_accuracy REAL NOT NULL,
    created_at TEXT NOT NULL
);
"""


def get_connection() -> sqlite3.Connection:
    DATA_DIR.mkdir(parents=True, exist_ok=True)
    connection = sqlite3.connect(DATABASE_PATH)
    connection.row_factory = sqlite3.Row
    return connection


def init_db() -> None:
    with get_connection() as connection:
        connection.execute(CREATE_EXPERIMENTS_TABLE)
        connection.commit()


def save_experiment(payload: Dict[str, Any], prediction: Dict[str, Any]) -> Dict[str, Any]:
    init_db()
    created_at = datetime.now(timezone.utc).isoformat()
    probabilities = prediction["probabilities"]

    values = {
        "experiment_name": payload["experiment_name"],
        "sepal_length": payload["sepal_length"],
        "sepal_width": payload["sepal_width"],
        "petal_length": payload["petal_length"],
        "petal_width": payload["petal_width"],
        "predicted_class": prediction["predicted_class"],
        "predicted_class_id": prediction["predicted_class_id"],
        "probability_setosa": probabilities["setosa"],
        "probability_versicolor": probabilities["versicolor"],
        "probability_virginica": probabilities["virginica"],
        "addon": payload.get("addon"),
        "model_accuracy": prediction["model_accuracy"],
        "created_at": created_at,
    }

    sql = """
    INSERT INTO experiments (
        experiment_name, sepal_length, sepal_width, petal_length, petal_width,
        predicted_class, predicted_class_id, probability_setosa,
        probability_versicolor, probability_virginica, addon, model_accuracy,
        created_at
    )
    VALUES (
        :experiment_name, :sepal_length, :sepal_width, :petal_length, :petal_width,
        :predicted_class, :predicted_class_id, :probability_setosa,
        :probability_versicolor, :probability_virginica, :addon, :model_accuracy,
        :created_at
    );
    """

    with get_connection() as connection:
        cursor = connection.execute(sql, values)
        connection.commit()
        values["id"] = cursor.lastrowid

    return values


def list_experiments(limit: int = 20) -> List[Dict[str, Any]]:
    init_db()
    with get_connection() as connection:
        rows = connection.execute(
            "SELECT * FROM experiments ORDER BY id DESC LIMIT ?;",
            (limit,),
        ).fetchall()
    return [dict(row) for row in rows]

