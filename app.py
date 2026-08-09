import streamlit as st
import pandas as pd
import plotly.express as px

from db import run_query


# ==========================================
# PAGE CONFIGURATION
# ==========================================

st.set_page_config(
    page_title="Employee Analytics",
    page_icon="👨‍💼",
    layout="wide"
)


# ==========================================
# TITLE
# ==========================================

st.title("👨‍💼 Employee Analytics Dashboard")
st.markdown("### MySQL + Python + Streamlit")

st.divider()


# ==========================================
# DATABASE TEST
# ==========================================

try:

    total_employees = run_query("""
        SELECT COUNT(*) AS total
        FROM employees;
    """)

    total_departments = run_query("""
        SELECT COUNT(*) AS total
        FROM departments;
    """)

    current_employees = run_query("""
        SELECT COUNT(*) AS total
        FROM dept_emp
        WHERE to_date = '9999-01-01';
    """)

    avg_salary = run_query("""
        SELECT ROUND(AVG(salary), 2) AS average_salary
        FROM salaries
        WHERE to_date = '9999-01-01';
    """)


    # ======================================
    # KPI CARDS
    # ======================================

    col1, col2, col3, col4 = st.columns(4)

    col1.metric(
        "Total Employees",
        f"{total_employees[0]['total']:,}"
    )

    col2.metric(
        "Departments",
        f"{total_departments[0]['total']:,}"
    )

    col3.metric(
        "Current Employees",
        f"{current_employees[0]['total']:,}"
    )

    col4.metric(
        "Average Salary",
        f"${avg_salary[0]['average_salary']:,.0f}"
    )


    st.divider()


    # ======================================
    # DEPARTMENT ANALYSIS
    # ======================================

    st.subheader("🏢 Employees by Department")

    department_data = run_query("""
        SELECT
            d.dept_name,
            COUNT(de.emp_no) AS employee_count
        FROM departments d
        JOIN dept_emp de
            ON d.dept_no = de.dept_no
        WHERE de.to_date = '9999-01-01'
        GROUP BY d.dept_no, d.dept_name
        ORDER BY employee_count DESC;
    """)

    department_df = pd.DataFrame(department_data)

    fig = px.bar(
        department_df,
        x="dept_name",
        y="employee_count",
        title="Current Employees by Department"
    )

    fig.update_layout(
        xaxis_title="Department",
        yaxis_title="Employees"
    )

    st.plotly_chart(
        fig,
        use_container_width=True
    )


except Exception as e:

    st.error("Unable to connect to MySQL.")

    st.exception(e)