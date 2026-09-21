import streamlit as st
import pandas as pd
import numpy as np
import plotly.express as px

# ---------------------------------------------------------------------------
# Data loading
# ---------------------------------------------------------------------------

@st.cache_data
def load_data() -> pd.DataFrame:
    df = pd.read_csv(
        "WA_Fn-UseC_-HR-Employee-Attrition.csv",
        encoding="utf-8-sig",
    )

    # Drop constant / ID columns that carry no analytical value
    df = df.drop(
        columns=["EmployeeCount", "StandardHours", "Over18", "EmployeeNumber"],
        errors="ignore",
    )

    # Null check — warn and drop rather than crash
    null_count = df.isnull().sum().sum()
    if null_count > 0:
        st.warning(
            f"{null_count} null value(s) found in the dataset. "
            "Those rows have been dropped before analysis."
        )
        df = df.dropna()

    # Numeric attrition flag for rate calculations
    df["AttritionFlag"] = (df["Attrition"] == "Yes").astype(int)

    # Readable Job Satisfaction labels
    sat_map = {1: "1 – Low", 2: "2 – Medium", 3: "3 – High", 4: "4 – Very High"}
    df["JobSatisfactionLabel"] = df["JobSatisfaction"].map(sat_map)

    return df


# ---------------------------------------------------------------------------
# Section 1 — Overview KPIs
# ---------------------------------------------------------------------------

def render_kpis(df: pd.DataFrame) -> None:
    st.subheader("📊 Overview KPIs")

    total = len(df)
    attrition_rate = df["AttritionFlag"].mean() * 100
    avg_tenure = df["YearsAtCompany"].mean()

    col1, col2, col3 = st.columns(3)
    col1.metric("Total Employees", f"{total:,}")
    col2.metric("Overall Attrition Rate", f"{attrition_rate:.1f}%")
    col3.metric("Average Tenure (Years)", f"{avg_tenure:.1f}")


# ---------------------------------------------------------------------------
# Section 2 — Attrition Rate by Department and Job Role
# ---------------------------------------------------------------------------

def render_dept_jobrole(df: pd.DataFrame) -> None:
    st.subheader("🏢 Attrition Rate by Department & Job Role")

    col1, col2 = st.columns(2)

    # By Department
    dept_df = (
        df.groupby("Department")["AttritionFlag"]
        .mean()
        .mul(100)
        .reset_index()
        .rename(columns={"AttritionFlag": "Attrition Rate (%)"})
        .sort_values("Attrition Rate (%)", ascending=False)
    )
    fig_dept = px.bar(
        dept_df,
        x="Department",
        y="Attrition Rate (%)",
        text_auto=".1f",
        color="Department",
        title="By Department",
    )
    fig_dept.update_traces(textposition="outside")
    fig_dept.update_layout(showlegend=False, yaxis_range=[0, 100])
    col1.plotly_chart(fig_dept, use_container_width=True)

    # By Job Role
    role_df = (
        df.groupby("JobRole")["AttritionFlag"]
        .mean()
        .mul(100)
        .reset_index()
        .rename(columns={"AttritionFlag": "Attrition Rate (%)"})
        .sort_values("Attrition Rate (%)", ascending=False)
    )
    fig_role = px.bar(
        role_df,
        x="Attrition Rate (%)",
        y="JobRole",
        orientation="h",
        text_auto=".1f",
        color="JobRole",
        title="By Job Role",
    )
    fig_role.update_traces(textposition="outside")
    fig_role.update_layout(showlegend=False, xaxis_range=[0, 100])
    col2.plotly_chart(fig_role, use_container_width=True)


# ---------------------------------------------------------------------------
# Section 3 — Attrition Rate: OverTime Yes vs No
# ---------------------------------------------------------------------------

def render_overtime(df: pd.DataFrame) -> None:
    st.subheader("⏱️ Attrition Rate: OverTime Yes vs No")

    ot_df = (
        df.groupby("OverTime")["AttritionFlag"]
        .mean()
        .mul(100)
        .reset_index()
        .rename(columns={"AttritionFlag": "Attrition Rate (%)"})
    )
    fig = px.bar(
        ot_df,
        x="OverTime",
        y="Attrition Rate (%)",
        text_auto=".1f",
        color="OverTime",
        color_discrete_map={"Yes": "#ef4444", "No": "#3b82f6"},
        title="Attrition Rate by OverTime Status",
    )
    fig.update_traces(textposition="outside")
    fig.update_layout(showlegend=False, yaxis_range=[0, 100], xaxis_title="OverTime")
    st.plotly_chart(fig, use_container_width=True)


# ---------------------------------------------------------------------------
# Section 4 — Attrition Rate vs Job Satisfaction
# ---------------------------------------------------------------------------

def render_job_satisfaction(df: pd.DataFrame) -> None:
    st.subheader("😊 Attrition Rate by Job Satisfaction Level")

    sat_df = (
        df.groupby(["JobSatisfaction", "JobSatisfactionLabel"])["AttritionFlag"]
        .mean()
        .mul(100)
        .reset_index()
        .rename(columns={"AttritionFlag": "Attrition Rate (%)"})
        .sort_values("JobSatisfaction")
    )
    fig = px.bar(
        sat_df,
        x="JobSatisfactionLabel",
        y="Attrition Rate (%)",
        text_auto=".1f",
        color="JobSatisfactionLabel",
        title="Attrition Rate by Job Satisfaction",
    )
    fig.update_traces(textposition="outside")
    fig.update_layout(
        showlegend=False,
        yaxis_range=[0, 100],
        xaxis_title="Job Satisfaction",
    )
    st.plotly_chart(fig, use_container_width=True)


# ---------------------------------------------------------------------------
# Section 5 — Median Monthly Income by Job Level × Attrition
# ---------------------------------------------------------------------------

def render_income_by_joblevel(df: pd.DataFrame) -> None:
    st.subheader("💰 Median Monthly Income by Job Level (Left vs Stayed)")

    income_df = (
        df.groupby(["JobLevel", "Attrition"])["MonthlyIncome"]
        .median()
        .reset_index()
        .rename(columns={"MonthlyIncome": "Median Monthly Income"})
    )
    income_df["JobLevel"] = income_df["JobLevel"].astype(str)

    fig = px.bar(
        income_df,
        x="JobLevel",
        y="Median Monthly Income",
        color="Attrition",
        barmode="group",
        text_auto=".0f",
        color_discrete_map={"Yes": "#ef4444", "No": "#3b82f6"},
        title="Median Monthly Income by Job Level — Left (Yes) vs Stayed (No)",
        labels={"JobLevel": "Job Level", "Attrition": "Left Company"},
    )
    fig.update_traces(textposition="outside")
    fig.update_layout(xaxis_title="Job Level (1 = Entry … 5 = Executive)")
    st.plotly_chart(fig, use_container_width=True)


# ---------------------------------------------------------------------------
# Section 6 — Average Tenure: Left vs Stayed
# ---------------------------------------------------------------------------

def render_tenure(df: pd.DataFrame) -> None:
    st.subheader("📅 Average Tenure: Employees Who Left vs Stayed")

    tenure_df = (
        df.groupby("Attrition")["YearsAtCompany"]
        .mean()
        .reset_index()
        .rename(columns={"YearsAtCompany": "Avg Years at Company"})
    )
    fig = px.bar(
        tenure_df,
        x="Attrition",
        y="Avg Years at Company",
        text_auto=".1f",
        color="Attrition",
        color_discrete_map={"Yes": "#ef4444", "No": "#3b82f6"},
        title="Average Tenure — Left (Yes) vs Stayed (No)",
        labels={"Attrition": "Left Company"},
    )
    fig.update_traces(textposition="outside")
    fig.update_layout(showlegend=False, xaxis_title="Left Company")
    st.plotly_chart(fig, use_container_width=True)


# ---------------------------------------------------------------------------
# Main
# ---------------------------------------------------------------------------

def main() -> None:
    st.set_page_config(
        page_title="Employee Attrition Dashboard",
        page_icon="📉",
        layout="wide",
    )

    st.title("📉 Employee Attrition Analytics Dashboard")
    st.caption("IBM HR Analytics · 1,470 employees · 35 features")

    df_full = load_data()

    # Sidebar filter
    with st.sidebar:
        st.header("Filters")
        all_depts = sorted(df_full["Department"].unique())
        selected_depts = st.multiselect(
            "Department",
            options=all_depts,
            default=all_depts,
        )

    df = df_full[df_full["Department"].isin(selected_depts)]

    if df.empty:
        st.warning("No data for the selected filter(s). Please broaden your selection.")
        return

    render_kpis(df)
    st.divider()
    render_dept_jobrole(df)
    st.divider()
    render_overtime(df)
    st.divider()
    render_job_satisfaction(df)
    st.divider()
    render_income_by_joblevel(df)
    st.divider()
    render_tenure(df)


if __name__ == "__main__":
    main()
