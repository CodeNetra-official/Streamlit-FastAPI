import requests
import streamlit as st

API_BASE_URL = "http://127.0.0.1:8000"

st.set_page_config(page_title="Iris Decision Tree", page_icon="🌸", layout="centered")

st.title("Iris Decision Tree Classifier")
st.caption("Enter flower measurements, call the FastAPI backend, and save the experiment in SQLite.")

with st.form("iris_prediction_form"):
    experiment_name = st.text_input("Experiment name", value="streamlit_experiment")
    addon = st.text_input("Addon / notes", value="tested from Streamlit")

    col1, col2 = st.columns(2)
    with col1:
        sepal_length = st.number_input("Sepal length (cm)", min_value=0.1, value=5.1, step=0.1)
        petal_length = st.number_input("Petal length (cm)", min_value=0.1, value=1.4, step=0.1)
    with col2:
        sepal_width = st.number_input("Sepal width (cm)", min_value=0.1, value=3.5, step=0.1)
        petal_width = st.number_input("Petal width (cm)", min_value=0.1, value=0.2, step=0.1)

    submitted = st.form_submit_button("Predict and save")

if submitted:
    payload = {
        "experiment_name": experiment_name,
        "sepal_length": sepal_length,
        "sepal_width": sepal_width,
        "petal_length": petal_length,
        "petal_width": petal_width,
        "addon": addon or None,
    }

    try:
        response = requests.post(f"{API_BASE_URL}/predict", json=payload, timeout=10)
        response.raise_for_status()
        result = response.json()

        st.success(f"Prediction: {result['predicted_class']}")
        st.metric("Model accuracy", f"{result['model_accuracy']:.2%}")
        st.write("Class probabilities")
        st.json(result["probabilities"])
        st.info(f"Saved experiment id: {result['saved_experiment_id']}")
    except requests.RequestException as exc:
        st.error(f"Could not reach the API at {API_BASE_URL}. Start FastAPI first. Details: {exc}")

st.divider()
st.subheader("Recent experiments")

try:
    response = requests.get(f"{API_BASE_URL}/experiments?limit=10", timeout=10)
    response.raise_for_status()
    experiments = response.json()["experiments"]
    if experiments:
        st.dataframe(experiments, use_container_width=True)
    else:
        st.write("No experiments saved yet.")
except requests.RequestException:
    st.write("Start the FastAPI backend to view saved experiments.")

