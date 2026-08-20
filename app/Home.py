import streamlit as st
import plotly.express as px

from utils.loader import load_data


st.set_page_config(
    page_title="Employee Productivity Analytics",
    page_icon="📊",
    layout="wide"
)


df = load_data()


st.title("Employee Productivity Analytics")

st.caption(
    "End-to-End HR Analytics & Machine Learning Platform"
)

st.markdown(
    """
    This application analyzes employee performance, identifies
    productivity drivers and uses machine learning to estimate
    employee productivity.
    """
)


# -----------------------------
# KPIs
# -----------------------------

total_employees = df["Employee_ID"].nunique()

avg_productivity = df["Productivity_Score"].mean()

avg_salary = df["Salary"].mean()

avg_attendance = df["Attendance"].mean()

avg_rating = df["Performance_Rating"].mean()


col1, col2, col3, col4, col5 = st.columns(5)

col1.metric(
    "Employees",
    f"{total_employees:,}"
)

col2.metric(
    "Avg Productivity",
    f"{avg_productivity:.1f}"
)

col3.metric(
    "Avg Salary",
    f"₹{avg_salary:,.0f}"
)

col4.metric(
    "Avg Attendance",
    f"{avg_attendance:.1f}%"
)

col5.metric(
    "Avg Rating",
    f"{avg_rating:.2f}"
)


st.divider()


# -----------------------------
# Department Productivity
# -----------------------------

department_productivity = (
    df.groupby("Department", as_index=False)
      ["Productivity_Score"]
      .mean()
      .sort_values(
          "Productivity_Score",
          ascending=False
      )
)


fig = px.bar(
    department_productivity,
    x="Department",
    y="Productivity_Score",
    title="Average Productivity by Department"
)

st.plotly_chart(
    fig,
    use_container_width=True
)


# -----------------------------
# Productivity Distribution
# -----------------------------

fig = px.histogram(
    df,
    x="Productivity_Score",
    nbins=30,
    title="Employee Productivity Distribution"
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