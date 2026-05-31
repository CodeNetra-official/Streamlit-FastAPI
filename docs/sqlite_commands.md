# SQLite Commands

Open the database:

```bash
sqlite3 data/iris_experiments.db
```

Show tables:

```sql
.tables
```

Show schema:

```sql
.schema experiments
```

Turn on readable output:

```sql
.headers on
.mode column
```

Show recent experiments:

```sql
SELECT id, experiment_name, sepal_length, sepal_width, petal_length, petal_width,
       predicted_class, model_accuracy, addon, created_at
FROM experiments
ORDER BY id DESC
LIMIT 10;
```

Count predictions by class:

```sql
SELECT predicted_class, COUNT(*) AS total
FROM experiments
GROUP BY predicted_class
ORDER BY total DESC;
```

Exit SQLite:

```sql
.quit
```

