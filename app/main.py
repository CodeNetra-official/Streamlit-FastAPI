from fastapi import FastAPI, Query

from app.database import init_db, list_experiments, save_experiment
from app.model import load_artifacts, predict_iris
from app.schemas import (
    ExperimentsResponse,
    IrisPredictionRequest,
    IrisPredictionResponse,
)
from app.training import ensure_model_exists

app = FastAPI(
    title="Iris Decision Tree Prediction API",
    description="FastAPI backend for classifying Iris flowers and saving experiments in SQLite.",
    version="1.0.0",
)


@app.on_event("startup")
def startup() -> None:
    ensure_model_exists()
    init_db()
    load_artifacts()


@app.get("/health")
def health() -> dict:
    artifacts = load_artifacts()
    return {
        "status": "ok",
        "model": artifacts["metadata"]["model_name"],
        "accuracy": artifacts["metadata"]["accuracy"],
    }


@app.post("/predict", response_model=IrisPredictionResponse)
def predict(request: IrisPredictionRequest) -> dict:
    payload = request.model_dump()
    features = [
        request.sepal_length,
        request.sepal_width,
        request.petal_length,
        request.petal_width,
    ]
    prediction = predict_iris(features)
    saved = save_experiment(payload, prediction)

    return {
        "predicted_class_id": prediction["predicted_class_id"],
        "predicted_class": prediction["predicted_class"],
        "probabilities": prediction["probabilities"],
        "model_accuracy": prediction["model_accuracy"],
        "saved_experiment_id": saved["id"],
        "created_at": saved["created_at"],
    }


@app.get("/experiments", response_model=ExperimentsResponse)
def experiments(limit: int = Query(default=20, ge=1, le=200)) -> dict:
    return {"experiments": list_experiments(limit=limit)}
