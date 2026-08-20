import streamlit as st
import plotly.express as px

from utils.loader import load_data


st.set_page_config(
    page_title="Business Insights",
    page_icon="💡",
    layout="wide"
)


df = load_data()


st.title("Automated Business Insights")


department_stats = (
    df.groupby("Department")
      ["Productivity_Score"]
      .mean()
      .sort_values(ascending=False)
)


best_department = department_stats.index[0]

weakest_department = department_stats.index[-1]


highest_employee = df.loc[
    df["Productivity_Score"].idxmax()
]

lowest_employee = df.loc[
    df["Productivity_Score"].idxmin()
]


c1, c2 = st.columns(2)


with c1:

    st.success(
        f"""
        Best Department

        {best_department}

        Average Productivity:
        {department_stats.iloc[0]:.2f}
        """
    )


with c2:

    st.error(
        f"""
        Weakest Department

        {weakest_department}

        Average Productivity:
        {department_stats.iloc[-1]:.2f}
        """
    )


st.divider()


c1, c2 = st.columns(2)


with c1:

    st.subheader("Highest Productivity")

    st.write(
        highest_employee["Name"]
    )

    st.metric(
        "Score",
        f"{highest_employee['Productivity_Score']:.2f}"
    )


with c2:

    st.subheader("Lowest Productivity")

    st.write(
        lowest_employee["Name"]
    )

    st.metric(
        "Score",
        f"{lowest_employee['Productivity_Score']:.2f}"
    )


# Training analysis

training_analysis = (
    df.groupby("Department", as_index=False)
      ["Training_Hours"]
      .mean()
)


fig = px.bar(
    training_analysis,
    x="Department",
    y="Training_Hours",
    title="Average Training Hours by Department"
)

st.plotly_chart(
    fig,
    use_container_width=True
)


low_training = training_analysis[
    training_analysis["Training_Hours"]
    <
    training_analysis["Training_Hours"].mean()
]


st.subheader("Training Suggestions")


for department in low_training["Department"]:

    st.write(
        f"• Consider increasing training opportunities for {department}."
    )
    
ranking = df[
    [
        "Employee_ID",
        "Name",
        "Department",
        "Productivity_Score"
    ]
].copy()


ranking["Rank"] = ranking[
    "Productivity_Score"
].rank(
    method="dense",
    ascending=False
)


def medal(score):

    if score >= 90:
        return "Gold"

    elif score >= 75:
        return "Silver"

    else:
        return "Bronze"


ranking["Performance_Tier"] = ranking[
    "Productivity_Score"
].apply(medal)


ranking = ranking.sort_values(
    "Productivity_Score",
    ascending=False
)


st.subheader("Employee Ranking")

st.dataframe(
    ranking,
    use_container_width=True,
    hide_index=True
)

def productivity_category(score):

    if score >= 90:
        return "Excellent"

    elif score >= 75:
        return "Good"

    elif score >= 60:
        return "Average"

    else:
        return "Poor"


df["Productivity_Category"] = (
    df["Productivity_Score"]
    .apply(productivity_category)
)

# --------------------------------------------------
# Footer
# --------------------------------------------------

st.markdown("---")

st.caption(
    "📊 Employee Productivity Analytics | "
    "SQL • Excel • Python • Machine Learning • Power BI • Streamlit"
)