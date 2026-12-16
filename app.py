
import streamlit as st
import pandas as pd
import numpy as np
import plotly.express as px

# PAGE CONFIG
st.set_page_config(
    page_title="Finance Root Cause Analysis",
    page_icon="📊",
    layout="wide"
)

# CUSTOM CSS
st.markdown("""
<style>

/* Main Background */
.stApp {
    background: linear-gradient(135deg, #071B33, #123B5D, #164E78);
    color: white;
}

/* Main Content */
section[data-testid="stMain"] {
    background: transparent;
}

/* Headings */
h1, h2, h3 {
    color: #FFFFFF !important;
}

/* Paragraph Text */
p, label, span {
    color: #E2EAF3;
}

/* Sidebar */
section[data-testid="stSidebar"] {
    background-color: #0B2545;
}

/* Metric Cards */
div[data-testid="stMetric"] {
    background-color: #16466B;
    padding: 18px;
    border-radius: 12px;
    border: 1px solid #3B82A0;
}

/* Metric Values */
div[data-testid="stMetricValue"] {
    color: #FFFFFF;
}

/* DataFrames */
div[data-testid="stDataFrame"] {
    background-color: #FFFFFF;
    border-radius: 10px;
}

/* Buttons */
.stDownloadButton button {
    background-color: #2196F3;
    color: white;
    border-radius: 8px;
    border: none;
}

/* File Uploader */
[data-testid="stFileUploader"] {
    background-color: #16466B;
    padding: 12px;
    border-radius: 10px;
}

</style>
""", unsafe_allow_html=True)
# HEADER
st.title("📊 Finance Root-Cause Analysis")
st.subheader("Financial Performance Monitoring Dashboard")

st.markdown("---")

# SIDEBAR
st.sidebar.title("Dashboard Controls")

uploaded_file = st.sidebar.file_uploader(
    "Upload Finance Dataset",
    type=["csv"]
)

if uploaded_file is None:

    st.info("Please upload your Finance CSV dataset.")

    # DEMO DATA
    np.random.seed(42)

    df = pd.DataFrame({
        "Date": pd.date_range(
            start="2025-01-01",
            periods=12,
            freq="MS"
        ),
        "Location": np.random.choice(
            ["Delhi", "Mumbai", "Guwahati", "Jaipur"],
            12
        ),
        "Product": np.random.choice(
            ["Personal Loan", "Home Loan", "Business Loan"],
            12
        ),
        "Revenue": np.random.randint(50000, 150000, 12),
        "Loan_Amount": np.random.randint(100000, 500000, 12),
        "Repayment": np.random.randint(50000, 300000, 12)
    })

    st.warning("Displaying sample demonstration data.")

else:
    df = pd.read_csv(uploaded_file)

# DATA OVERVIEW
st.header("1. Dataset Overview")

col1, col2, col3 = st.columns(3)

col1.metric("Total Records", f"{len(df):,}")
col2.metric("Total Columns", len(df.columns))
col3.metric(
    "Missing Values",
    f"{df.isnull().sum().sum():,}"
)

with st.expander("View Dataset"):
    st.dataframe(df, use_container_width=True)

# DATA QUALITY
st.header("2. Data Quality Analysis")

quality = pd.DataFrame({
    "Column": df.columns,
    "Data Type": df.dtypes.astype(str).values,
    "Missing Values": df.isnull().sum().values
})

st.dataframe(quality, use_container_width=True)

# KPI
st.header("3. Financial KPIs")

numeric_columns = df.select_dtypes(
    include=np.number
).columns.tolist()

if numeric_columns:

    metric = st.selectbox(
        "Select Financial Metric",
        numeric_columns
    )

    col1, col2, col3 = st.columns(3)

    col1.metric(
        "Total",
        f"{df[metric].sum():,.2f}"
    )

    col2.metric(
        "Average",
        f"{df[metric].mean():,.2f}"
    )

    col3.metric(
        "Maximum",
        f"{df[metric].max():,.2f}"
    )

    # SEGMENT ANALYSIS
    st.header("4. Segment Analysis")

    categories = [
        col for col in df.columns
        if col not in numeric_columns
    ]

    if categories:

        category = st.selectbox(
            "Select Business Segment",
            categories
        )

        segment = (
            df.groupby(category)[metric]
            .sum()
            .reset_index()
        )

        fig = px.bar(
            segment,
            x=category,
            y=metric,
            color=category,
            title="Financial Performance by Segment"
        )

        st.plotly_chart(
            fig,
            use_container_width=True
        )

    # TREND ANALYSIS
    st.header("5. Financial Trend Analysis")

    date_columns = [
        col for col in df.columns
        if "date" in col.lower()
    ]

    if date_columns:

        date_col = st.selectbox(
            "Select Date Column",
            date_columns
        )

        trend = df.copy()

        trend[date_col] = pd.to_datetime(
            trend[date_col],
            errors="coerce"
        )

        trend = trend.dropna(subset=[date_col])

        trend["Month"] = (
            trend[date_col]
            .dt.to_period("M")
            .astype(str)
        )

        monthly = (
            trend.groupby("Month")[metric]
            .sum()
            .reset_index()
        )

        fig = px.line(
            monthly,
            x="Month",
            y=metric,
            markers=True,
            title="Monthly Financial Trend"
        )

        st.plotly_chart(
            fig,
            use_container_width=True
        )

    # ROOT CAUSE
    st.header("6. Root Cause Analysis")

    st.write(
        "Analyze financial performance across locations "
        "and products to identify potential business drivers."
    )

    st.info(
        "Compare periods and investigate possible causes "
        "before concluding that a factor caused the decline."
    )

    # DOWNLOAD
    st.header("7. Download Report Data")

    csv = df.to_csv(index=False).encode("utf-8")

    st.download_button(
        "Download CSV Report",
        csv,
        "finance_analysis_report.csv",
        "text/csv"
    )

st.markdown("---")

st.markdown(
    "**Developed by Shreyas Rastogi**  \n"
    "Data Science | Financial Analytics | Machine Learning"
)