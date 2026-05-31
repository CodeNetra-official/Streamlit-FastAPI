# Database Layer Explanation

The database uses SQLite through Python's built-in `sqlite3` module.

Main file:

- `app/database.py`

Database path:

- `data/iris_experiments.db`

Table:

- `experiments`

Important columns:

- feature columns: `sepal_length`, `sepal_width`, `petal_length`, `petal_width`
- prediction columns: `predicted_class`, `predicted_class_id`, probability columns
- experiment context: `experiment_name`, `addon`
- audit fields: `model_accuracy`, `created_at`

Every `/predict` request creates a new row so you can track user experiments over time.

