# Iris Decision Tree ML Prediction Project

End-to-end machine learning project for classifying Iris flowers with:

- Decision Tree model
- FastAPI backend
- Streamlit frontend
- SQLite experiment logging
- curl/Postman examples
- layer-by-layer documentation

## Project Structure

```text
iris-decision-tree-ml/
  app/
    config.py
    database.py
    main.py
    model.py
    schemas.py
    training.py
  frontend/
    streamlit_app.py
  scripts/
    train_model.py
  docs/
    explanation_api_examples.md
    explanation_backend.md
    explanation_database.md
    explanation_frontend.md
    explanation_model.md
    sqlite_commands.md
  examples/
    curl_examples.sh
  data/
  models/
  requirements.txt
```

## Setup

From this project folder:

```bash
python3 -m venv .venv
source .venv/bin/activate
pip install -r requirements.txt
```

If you are using the parent workspace virtual environment:

```bash
cd "/Users/saichandrareddy/Documents/New project/iris-decision-tree-ml"
../.venv/bin/python -m pip install -r requirements.txt
```

## Train The Model

```bash
python scripts/train_model.py
```

This creates:

- `models/iris_decision_tree.joblib`
- `models/iris_decision_tree_metadata.json`

The API also trains the model automatically on startup if these files are missing.

## Run FastAPI Backend

```bash
uvicorn app.main:app --reload
```

API docs:

- Swagger UI: http://127.0.0.1:8000/docs
- Health check: http://127.0.0.1:8000/health

## Run Streamlit Frontend

Open a second terminal and run:

```bash
streamlit run frontend/streamlit_app.py
```

Streamlit usually opens at:

- http://localhost:8501

## Example Prediction With curl

```bash
curl -X POST "http://127.0.0.1:8000/predict" \
  -H "Content-Type: application/json" \
  -d '{
    "experiment_name": "curl_test",
    "sepal_length": 5.1,
    "sepal_width": 3.5,
    "petal_length": 1.4,
    "petal_width": 0.2,
    "addon": "manual test"
  }'
```

Expected response shape:

```json
{
  "predicted_class_id": 0,
  "predicted_class": "setosa",
  "probabilities": {
    "setosa": 1.0,
    "versicolor": 0.0,
    "virginica": 0.0
  },
  "model_accuracy": 0.9333333333333333,
  "saved_experiment_id": 1,
  "created_at": "2026-05-31T..."
}
```

## SQLite Commands

Open the database:

```bash
sqlite3 data/iris_experiments.db
```

Show recent rows:

```sql
.headers on
.mode column
SELECT id, experiment_name, sepal_length, sepal_width, petal_length, petal_width,
       predicted_class, model_accuracy, addon, created_at
FROM experiments
ORDER BY id DESC
LIMIT 10;
```

More database commands are in `docs/sqlite_commands.md`.

## Documentation

- `docs/explanation_model.md`
- `docs/explanation_backend.md`
- `docs/explanation_frontend.md`
- `docs/explanation_database.md`
- `docs/explanation_api_examples.md`
- `docs/sqlite_commands.md`

