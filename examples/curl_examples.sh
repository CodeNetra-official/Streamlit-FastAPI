#!/usr/bin/env bash

# Health check
curl -X GET "http://127.0.0.1:8000/health"

# Predict Iris class and save a SQLite experiment row
curl -X POST "http://127.0.0.1:8000/predict" \
  -H "Content-Type: application/json" \
  -d '{
    "experiment_name": "postman_or_curl_test",
    "sepal_length": 5.1,
    "sepal_width": 3.5,
    "petal_length": 1.4,
    "petal_width": 0.2,
    "addon": "example request from curl"
  }'

# Show recent saved experiments
curl -X GET "http://127.0.0.1:8000/experiments?limit=5"

