from typing import Dict, List, Optional

from pydantic import BaseModel, Field


class IrisPredictionRequest(BaseModel):
    sepal_length: float = Field(..., gt=0, example=5.1)
    sepal_width: float = Field(..., gt=0, example=3.5)
    petal_length: float = Field(..., gt=0, example=1.4)
    petal_width: float = Field(..., gt=0, example=0.2)
    experiment_name: str = Field(default="manual_experiment", min_length=1)
    addon: Optional[str] = Field(
        default=None,
        description="Optional notes, batch id, user label, or other experiment context.",
    )


class IrisPredictionResponse(BaseModel):
    predicted_class_id: int
    predicted_class: str
    probabilities: Dict[str, float]
    model_accuracy: float
    saved_experiment_id: int
    created_at: str


class ExperimentRecord(BaseModel):
    id: int
    experiment_name: str
    sepal_length: float
    sepal_width: float
    petal_length: float
    petal_width: float
    predicted_class: str
    predicted_class_id: int
    probability_setosa: float
    probability_versicolor: float
    probability_virginica: float
    addon: Optional[str]
    model_accuracy: float
    created_at: str


class ExperimentsResponse(BaseModel):
    experiments: List[ExperimentRecord]

