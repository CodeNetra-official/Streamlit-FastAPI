# Model Layer Explanation

The model layer trains a `DecisionTreeClassifier` using the classic Iris dataset from scikit-learn.

Main files:

- `app/training.py`: loads the dataset, splits train/test data, trains the decision tree, calculates accuracy, and saves artifacts.
- `app/model.py`: loads the saved model and metadata, then exposes one prediction function used by FastAPI.
- `scripts/train_model.py`: command-line entry point for retraining the model.

Input features:

- `sepal_length`
- `sepal_width`
- `petal_length`
- `petal_width`

Output classes:

- `setosa`
- `versicolor`
- `virginica`

The trained model is saved to `models/iris_decision_tree.joblib`. Metadata such as accuracy, feature names, and class names is saved to `models/iris_decision_tree_metadata.json`.

