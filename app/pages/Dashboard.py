import streamlit as st
import plotly.express as px

from utils.loader import load_data


st.set_page_config(
    page_title="HR Dashboard",
    page_icon="📈",
    layout="wide"
)


df = load_data()


st.title("Interactive Employee Dashboard")


# -----------------------------
# Filters
# -----------------------------

st.sidebar.header("Filters")


departments = st.sidebar.multiselect(
    "Department",
    sorted(df["Department"].dropna().unique()),
    default=sorted(df["Department"].dropna().unique())
)


filtered = df[
    df["Department"].isin(departments)
]


# -----------------------------
# KPIs
# -----------------------------

c1, c2, c3, c4 = st.columns(4)

c1.metric(
    "Employees",
    f"{filtered['Employee_ID'].nunique():,}"
)

c2.metric(
    "Avg Productivity",
    f"{filtered['Productivity_Score'].mean():.2f}"
)

c3.metric(
    "Avg Attendance",
    f"{filtered['Attendance'].mean():.2f}%"
)

c4.metric(
    "Avg Salary",
    f"₹{filtered['Salary'].mean():,.0f}"
)


# -----------------------------
# Charts
# -----------------------------

left, right = st.columns(2)


with left:

    fig = px.box(
        filtered,
        x="Department",
        y="Salary",
        title="Salary by Department"
    )

    st.plotly_chart(
        fig,
        use_container_width=True
    )


with right:

    fig = px.scatter(
        filtered,
        x="Attendance",
        y="Productivity_Score",
        color="Department",
        title="Attendance vs Productivity",
        hover_data=["Name"]
    )

    st.plotly_chart(
        fig,
        use_container_width=True
    )


left, right = st.columns(2)


with left:

    fig = px.scatter(
        filtered,
        x="Experience",
        y="Productivity_Score",
        color="Department",
        title="Experience vs Productivity"
    )

    st.plotly_chart(
        fig,
        use_container_width=True
    )


with right:

    fig = px.scatter(
        filtered,
        x="Salary",
        y="Productivity_Score",
        color="Department",
        title="Salary vs Productivity"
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