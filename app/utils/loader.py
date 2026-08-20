import os
import joblib
import pandas as pd


BASE_DIR = os.path.dirname(
    os.path.dirname(
        os.path.dirname(os.path.abspath(__file__))
    )
)


DATA_PATH = os.path.join(
    BASE_DIR,
    "data",
    "cleaned_employee_database.csv"
)

MODEL_PATH = os.path.join(
    BASE_DIR,
    "models",
    "streamlit_productivity_model.pkl"
)

FEATURE_PATH = os.path.join(
    BASE_DIR,
    "models",
    "streamlit_features.pkl"
)


def load_data():
    return pd.read_csv(DATA_PATH)


def load_model():
    model = joblib.load(MODEL_PATH)
    features = joblib.load(FEATURE_PATH)

    return model, features