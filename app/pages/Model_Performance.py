import streamlit as st
import pandas as pd
import plotly.express as px

from sklearn.model_selection import train_test_split
from sklearn.metrics import (
    mean_absolute_error,
    mean_squared_error,
    r2_score
)

import numpy as np

from utils.loader import load_data, load_model


st.set_page_config(
    page_title="Model Performance",
    page_icon="🧠",
    layout="wide"
)


st.title("Machine Learning Model Performance")


df = load_data()

model, features = load_model()


X = df[features]

y = df["Productivity_Score"]


_, X_test, _, y_test = train_test_split(
    X,
    y,
    test_size=0.20,
    random_state=42
)


pred = model.predict(X_test)


mae = mean_absolute_error(
    y_test,
    pred
)

rmse = np.sqrt(
    mean_squared_error(
        y_test,
        pred
    )
)

r2 = r2_score(
    y_test,
    pred
)


c1, c2, c3 = st.columns(3)

c1.metric(
    "R² Score",
    f"{r2:.3f}"
)

c2.metric(
    "MAE",
    f"{mae:.2f}"
)

c3.metric(
    "RMSE",
    f"{rmse:.2f}"
)


results = pd.DataFrame({
    "Actual": y_test,
    "Predicted": pred
})


fig = px.scatter(
    results,
    x="Actual",
    y="Predicted",
    title="Actual vs Predicted Productivity"
)

st.plotly_chart(
    fig,
    use_container_width=True
)


results["Residual"] = (
    results["Actual"]
    -
    results["Predicted"]
)


fig = px.histogram(
    results,
    x="Residual",
    nbins=30,
    title="Residual Distribution"
)

st.plotly_chart(
    fig,
    use_container_width=True
)

if hasattr(model, "feature_importances_"):

    importance = pd.DataFrame({
        "Feature": features,
        "Importance": model.feature_importances_
    })

    importance = importance.sort_values(
        "Importance",
        ascending=True
    )


    fig = px.bar(
        importance,
        x="Importance",
        y="Feature",
        orientation="h",
        title="Factors Influencing Productivity"
    )


    st.plotly_chart(
        fig,
        use_container_width=True
    )
    
# --------------------------------------------------
# Footer
# --------------------------------------------------

st.markdown("---")

st.caption(
    "📊 Employee Productivity Analytics | "
    "SQL • Excel • Python • Machine Learning • Power BI • Streamlit"
)