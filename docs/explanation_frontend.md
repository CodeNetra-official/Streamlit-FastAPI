# Frontend Layer Explanation

The frontend uses Streamlit.

Main file:

- `frontend/streamlit_app.py`

The Streamlit app provides a form where a user enters four Iris measurements, an experiment name, and optional addon notes. When submitted, it calls the FastAPI `/predict` endpoint and displays:

- predicted Iris class
- model accuracy
- class probabilities
- saved experiment id

It also calls `/experiments` to show recent SQLite records in a table.

