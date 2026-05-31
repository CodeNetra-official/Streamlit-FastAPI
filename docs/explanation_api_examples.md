# API And Postman Examples

Use these examples after starting FastAPI:

```bash
uvicorn app.main:app --reload
```

Health check:

```bash
curl -X GET "http://127.0.0.1:8000/health"
```

Prediction request:

```bash
curl -X POST "http://127.0.0.1:8000/predict" \
  -H "Content-Type: application/json" \
  -d '{
    "experiment_name": "postman_test",
    "sepal_length": 5.1,
    "sepal_width": 3.5,
    "petal_length": 1.4,
    "petal_width": 0.2,
    "addon": "first manual test"
  }'
```

For Postman:

- Method: `POST`
- URL: `http://127.0.0.1:8000/predict`
- Headers: `Content-Type: application/json`
- Body type: raw JSON

```json
{
  "experiment_name": "postman_test",
  "sepal_length": 5.1,
  "sepal_width": 3.5,
  "petal_length": 1.4,
  "petal_width": 0.2,
  "addon": "first manual test"
}
```

Recent experiments:

```bash
curl -X GET "http://127.0.0.1:8000/experiments?limit=5"
```

