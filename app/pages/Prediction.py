# pages/2_Prediction.py

import streamlit as st
import pandas as pd

from utils.loader import load_model
from utils.recommendations import get_recommendations



# --------------------------------------------------
# Page Configuration
# --------------------------------------------------

st.set_page_config(
    page_title="Productivity Prediction",
    page_icon="📊",
    layout="wide"
)


# --------------------------------------------------
# Page Title
# --------------------------------------------------

st.title("📊 Employee Productivity Prediction")

st.caption(
    "Predict employee productivity using key performance indicators."
)


# --------------------------------------------------
# Load Model
# --------------------------------------------------

with st.spinner("Loading Model..."):

    model, features = load_model()


# --------------------------------------------------
# Prediction Form
# --------------------------------------------------

st.subheader("Employee Information")


col1, col2 = st.columns(2)


# --------------------------------------------------
# Column 1
# --------------------------------------------------

with col1:

    attendance = st.number_input(
        "Attendance (%)",
        min_value=0.0,
        max_value=100.0,
        value=None,
        placeholder=90
    )


    experience = st.number_input(
        "Experience (Years)",
        min_value=0.0,
        max_value=50.0,
        value=None,
        placeholder=5
    )


    salary = st.number_input(
        "Salary (₹)",
        min_value=0.0,
        max_value=10000000.0,
        value=None,
        placeholder=50000
    )


    projects = st.number_input(
        "Projects Completed",
        min_value=0,
        max_value=500,
        value=None,
        placeholder=5
    )


# --------------------------------------------------
# Column 2
# --------------------------------------------------

with col2:

    training = st.number_input(
        "Training Hours",
        min_value=0.0,
        max_value=500.0,
        value=None,
        placeholder=20
    )


    rating = st.number_input(
        "Performance Rating",
        min_value=1.0,
        max_value=5.0,
        value=None,
        placeholder=4
    )


    working_hours = st.number_input(
        "Working Hours / Week",
        min_value=0.0,
        max_value=100.0,
        value=None,
        placeholder=40
    )


    overtime = st.number_input(
        "Overtime Hours",
        min_value=0.0,
        max_value=100.0,
        value=None,
        placeholder=10
    )


# --------------------------------------------------
# Validation
# --------------------------------------------------

all_fields_filled = (

    attendance is not None

    and experience is not None

    and salary is not None

    and projects is not None

    and training is not None

    and rating is not None

    and working_hours is not None

    and overtime is not None

)


if not all_fields_filled:

    st.info(
        "Please fill in all required fields to enable prediction."
    )


# --------------------------------------------------
# Prediction Button
# --------------------------------------------------

predict = st.button(
    "Predict Productivity",
    disabled=not all_fields_filled,
    use_container_width=True
)


# --------------------------------------------------
# Prediction
# --------------------------------------------------

if predict:

    # ----------------------------------------------
    # Create Employee Data
    # ----------------------------------------------

    employee = pd.DataFrame({

        "Attendance": [attendance],

        "Experience": [experience],

        "Salary": [salary],

        "Projects_Completed": [projects],

        "Training_Hours": [training],

        "Performance_Rating": [rating],

        "Working_Hours": [working_hours],

        "Overtime_Hours": [overtime]

    })


    # ----------------------------------------------
    # Ensure Exact Model Feature Order
    # ----------------------------------------------

    employee = employee[features]


    # ----------------------------------------------
    # Prediction
    # ----------------------------------------------

    prediction = model.predict(
        employee
    )[0]


    prediction = float(prediction)


    # ----------------------------------------------
    # Productivity Category
    # ----------------------------------------------

    if prediction >= 90:

        category = "Excellent"

        risk = "Low"

        result_color = "success"


    elif prediction >= 75:

        category = "Good"

        risk = "Low"

        result_color = "success"


    elif prediction >= 60:

        category = "Average"

        risk = "Medium"

        result_color = "warning"


    else:

        category = "Poor"

        risk = "High"

        result_color = "error"


    # ----------------------------------------------
    # Recommendations
    # ----------------------------------------------

    result = get_recommendations(
    attendance,
    training,
    overtime,
    rating,
    prediction
)




    # ----------------------------------------------
    # Display Results
    # ----------------------------------------------

    st.divider()

    st.subheader(
        "Prediction Result"
    )


    if result["color"] == "success":
        
        st.success(result["title"])
        
    elif result["color"] == "warning":
        
        st.warning(result["title"])
        
    else:
        st.error(result["title"])


    # ----------------------------------------------
    # Metrics
    # ----------------------------------------------

    col1, col2, col3 = st.columns(3)


    col1.metric(

        "Predicted Productivity",

        f"{prediction:.2f}"

    )


    col2.metric(

        "Productivity Category",

        category

    )


    col3.metric(

        "Performance Risk",

        risk

    )


    # ----------------------------------------------
    # Recommendations
    # ----------------------------------------------

    st.subheader(
        "💡 Recommendations"
    )


    for recommendation in result["recommendations"]:
            
            st.write("✅", recommendation)


    # ----------------------------------------------
    # Employee Summary
    # ----------------------------------------------

    st.subheader(
        "Employee Summary"
    )


    summary = pd.DataFrame({

        "Feature": [

            "Attendance",

            "Experience",

            "Salary",

            "Projects Completed",

            "Training Hours",

            "Performance Rating",

            "Working Hours",

            "Overtime Hours",

            "Predicted Productivity",

            "Productivity Category",

            "Performance Risk"

        ],


        "Value": [

            f"{attendance:.1f}%",

            f"{experience:.1f} years",

            f"₹{salary:,.0f}",

            projects,

            f"{training:.1f} hours",

            f"{rating:.1f}",

            f"{working_hours:.1f} hours",

            f"{overtime:.1f} hours",

            f"{prediction:.2f}",

            category,

            risk

        ]

    })


    st.dataframe(

        summary,

        use_container_width=True,

        hide_index=True

    )


    # ----------------------------------------------
    # Download Prediction Report
    # ----------------------------------------------

    csv = summary.to_csv(
        index=False
    )


    st.download_button(

        "⬇️ Download Prediction Report",

        csv,

        file_name="Employee_Productivity_Prediction.csv",

        mime="text/csv",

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