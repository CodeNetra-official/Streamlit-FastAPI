# Backend Layer Explanation

The backend uses FastAPI and exposes HTTP endpoints for prediction and experiment history.

Main file:

- `app/main.py`

Endpoints:

- `GET /health`: verifies the API is running and returns model accuracy.
- `POST /predict`: accepts Iris measurements, predicts the class, saves the experiment, and returns the prediction.
- `GET /experiments?limit=20`: returns recent saved experiment rows from SQLite.

When the API starts, it checks that the model and database exist. If the model is missing, the backend trains it automatically.

