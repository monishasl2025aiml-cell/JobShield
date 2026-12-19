import streamlit as st
import pandas as pd
import plotly.express as px
from pathlib import Path

# Page configuration
st.set_page_config(
    page_title="Analytics | JobShield",
    page_icon="📊",
    layout="wide"
)

# Project directory
BASE_DIR = Path(__file__).resolve().parent.parent

# Custom CSS
st.markdown("""
<style>

.title {
    font-size: 42px;
    font-weight: 800;
    color: #2DD4BF;
}

.subtitle {
    color: #94A3B8;
    font-size: 17px;
    margin-bottom: 30px;
}

[data-testid="stMetric"] {
    background-color: #182235;
    padding: 20px;
    border-radius: 15px;
    border: 1px solid #334155;
}

[data-testid="stMetricValue"] {
    color: #2DD4BF;
}

</style>
""", unsafe_allow_html=True)

# Load dataset
def load_data():

    dataset_path = (
        BASE_DIR / "dataset" / "fake_job_postings.csv"
    )

    if dataset_path.exists():
        return pd.read_csv(dataset_path)

    st.title("📊 Analytics Dashboard")

    st.info(
        "Upload the original Kaggle dataset "
        "to explore interactive analytics."
    )

    st.link_button(
        "Download Dataset from Kaggle",
        "https://www.kaggle.com/datasets/shivamb/real-or-fake-fake-jobposting-prediction"
    )

    uploaded_file = st.file_uploader(
        "Upload fake_job_postings.csv",
        type=["csv"]
    )

    if uploaded_file is None:
        st.stop()

    try:
        df = pd.read_csv(uploaded_file)

    except (ValueError, UnicodeDecodeError):
        st.error("Unable to read the CSV file.")
        st.stop()

    required_columns = {
        "title",
        "location",
        "department",
        "employment_type",
        "fraudulent"
    }

    if not required_columns.issubset(df.columns):
        st.error("Please upload the correct JobShield dataset.")
        st.stop()

    if df.empty or not df["fraudulent"].isin([0, 1]).all():
        st.error("The dataset contains invalid records.")
        st.stop()

    return df

@st.cache_data
def load_results():

    results = pd.read_csv(
        BASE_DIR / "models" / "model_results.csv"
    )

    return results


df = load_data()
results = load_results()

# Sidebar
st.sidebar.title("🛡️ JobShield")

st.sidebar.info(
    "Explore job posting trends and model performance."
)

st.sidebar.markdown("### Dataset Information")
st.sidebar.write("Source: Kaggle")
st.sidebar.write("Domain: Recruitment Fraud")
st.sidebar.write("Algorithm: Logistic Regression")

# Main heading
st.markdown(
    '<div class="title">📊 Analytics Dashboard</div>',
    unsafe_allow_html=True
)

st.markdown(
    '<div class="subtitle">Explore dataset insights, '
    'fraud patterns and machine learning performance.</div>',
    unsafe_allow_html=True
)

# Dataset statistics
total_jobs = len(df)

genuine_jobs = int((df["fraudulent"] == 0).sum())

fraud_jobs = int((df["fraudulent"] == 1).sum())

fraud_percentage = (fraud_jobs / total_jobs) * 100

col1, col2, col3, col4 = st.columns(4)

col1.metric("Total Jobs", f"{total_jobs:,}")

col2.metric("Genuine Jobs", f"{genuine_jobs:,}")

col3.metric("Fraudulent Jobs", f"{fraud_jobs:,}")

col4.metric("Fraud Rate", f"{fraud_percentage:.2f}%")

st.caption("Statistics are calculated from the original dataset.")

st.divider()

# Dashboard tabs
tab1, tab2, tab3 = st.tabs([
    "📈 Dataset Insights",
    "🤖 Model Performance",
    "📋 Dataset Explorer"
])

# -----------------------------------
# TAB 1 - DATASET INSIGHTS
# -----------------------------------

with tab1:

    st.subheader("Job Posting Distribution")

    distribution = pd.DataFrame({
        "Category": ["Genuine", "Fraudulent"],
        "Count": [genuine_jobs, fraud_jobs]
    })

    col1, col2 = st.columns(2)

    with col1:

        fig1 = px.pie(
            distribution,
            values="Count",
            names="Category",
            title="Genuine vs Fraudulent Jobs",
            hole=0.5,
            color="Category",
            color_discrete_map={
                "Genuine": "#14B8A6",
                "Fraudulent": "#EF4444"
            }
        )

        fig1.update_traces(
            textinfo="percent+label"
        )

        fig1.update_layout(
            template="plotly_dark",
            paper_bgcolor="rgba(0,0,0,0)",
            plot_bgcolor="rgba(0,0,0,0)"
        )

        st.plotly_chart(
            fig1,
            use_container_width=True
        )

    with col2:

        fig2 = px.bar(
            distribution,
            x="Category",
            y="Count",
            color="Category",
            text="Count",
            title="Job Classification Count",
            color_discrete_map={
                "Genuine": "#14B8A6",
                "Fraudulent": "#EF4444"
            }
        )

        fig2.update_layout(
            template="plotly_dark",
            paper_bgcolor="rgba(0,0,0,0)",
            plot_bgcolor="rgba(0,0,0,0)",
            showlegend=False
        )

        st.plotly_chart(
            fig2,
            use_container_width=True
        )

    st.info(
        "The dataset contains significantly more genuine "
        "job postings than fraudulent postings. "
        "This is called class imbalance."
    )

    st.divider()

    # Top 10 job titles
    st.subheader("Top 10 Most Common Job Titles")

    top_jobs = (
        df["title"]
        .value_counts()
        .head(10)
        .reset_index()
    )

    top_jobs.columns = ["Job Title", "Count"]

    fig3 = px.bar(
        top_jobs,
        x="Count",
        y="Job Title",
        orientation="h",
        text="Count",
        color="Count",
        color_continuous_scale="Teal"
    )

    fig3.update_layout(
        template="plotly_dark",
        paper_bgcolor="rgba(0,0,0,0)",
        plot_bgcolor="rgba(0,0,0,0)",
        yaxis={
            "categoryorder": "total ascending"
        },
        height=500
    )

    st.plotly_chart(
        fig3,
        use_container_width=True
    )

    st.divider()

    # Employment type analysis
    st.subheader("Employment Type Analysis")

    employment_df = df.copy()

    employment_df["employment_type"] = (
        employment_df["employment_type"]
        .fillna("Not Specified")
    )

    employment_df["Status"] = (
        employment_df["fraudulent"].map({
            0: "Genuine",
            1: "Fraudulent"
        })
    )

    employment_counts = (
        employment_df
        .groupby(["employment_type", "Status"])
        .size()
        .reset_index(name="Count")
    )

    fig4 = px.bar(
        employment_counts,
        x="employment_type",
        y="Count",
        color="Status",
        barmode="group",
        text="Count",
        labels={
            "employment_type": "Employment Type"
        },
        color_discrete_map={
            "Genuine": "#14B8A6",
            "Fraudulent": "#EF4444"
        }
    )

    fig4.update_layout(
        template="plotly_dark",
        paper_bgcolor="rgba(0,0,0,0)",
        plot_bgcolor="rgba(0,0,0,0)"
    )

    st.plotly_chart(
        fig4,
        use_container_width=True
    )

    st.divider()

    # Fraud rate by employment type
    st.subheader("Fraud Rate by Employment Type")

    fraud_rates = (
        employment_df
        .groupby("employment_type")["fraudulent"]
        .mean()
        .mul(100)
        .reset_index()
    )

    fraud_rates.columns = [
        "Employment Type",
        "Fraud Rate"
    ]

    fig5 = px.bar(
        fraud_rates,
        x="Employment Type",
        y="Fraud Rate",
        color="Fraud Rate",
        color_continuous_scale="Reds",
        text_auto=".2f"
    )

    fig5.update_layout(
        template="plotly_dark",
        paper_bgcolor="rgba(0,0,0,0)",
        plot_bgcolor="rgba(0,0,0,0)",
        yaxis_title="Fraud Rate (%)"
    )

    st.plotly_chart(
        fig5,
        use_container_width=True
    )

    st.caption(
        "Fraud rates represent the proportion of fraudulent "
        "postings within each employment category."
    )


# -----------------------------------
# TAB 2 - MODEL PERFORMANCE
# -----------------------------------

with tab2:

    st.subheader("Machine Learning Performance")

    st.success(
        "Selected Model: Logistic Regression"
    )

    lr = results[
        results["Model"] == "Logistic Regression"
    ].iloc[0]

    col1, col2, col3, col4 = st.columns(4)

    col1.metric(
        "Accuracy",
        f"{lr['Accuracy'] * 100:.2f}%"
    )

    col2.metric(
        "Precision",
        f"{lr['Precision'] * 100:.2f}%"
    )

    col3.metric(
        "Recall",
        f"{lr['Recall'] * 100:.2f}%"
    )

    col4.metric(
        "F1 Score",
        f"{lr['F1 Score'] * 100:.2f}%"
    )

    st.divider()

    st.subheader("Algorithm Comparison")

    comparison = results.melt(
        id_vars="Model",
        value_vars=[
            "Accuracy",
            "Precision",
            "Recall",
            "F1 Score"
        ],
        var_name="Metric",
        value_name="Score"
    )

    comparison["Score"] = (
        comparison["Score"] * 100
    )

    fig6 = px.bar(
        comparison,
        x="Metric",
        y="Score",
        color="Model",
        barmode="group",
        text_auto=".2f",
        color_discrete_map={
            "Logistic Regression": "#14B8A6",
            "Naive Bayes": "#818CF8"
        }
    )

    fig6.update_layout(
        template="plotly_dark",
        paper_bgcolor="rgba(0,0,0,0)",
        plot_bgcolor="rgba(0,0,0,0)",
        yaxis_title="Score (%)",
        yaxis_range=[0, 110]
    )

    st.plotly_chart(
        fig6,
        use_container_width=True
    )

    st.subheader("Performance Comparison Table")

    performance_table = results.copy()

    for column in [
        "Accuracy",
        "Precision",
        "Recall",
        "F1 Score"
    ]:
        performance_table[column] = (
            performance_table[column] * 100
        ).round(2)

    st.dataframe(
        performance_table,
        use_container_width=True,
        hide_index=True
    )

    st.caption("All performance metrics are percentages.")

    st.divider()

    # Confusion matrices
    st.subheader("Confusion Matrices")

    col1, col2 = st.columns(2)

    lr_image = BASE_DIR / "assets" / "lr_confusion_matrix.png"

    nb_image = BASE_DIR / "assets" / "nb_confusion_matrix.png"

    with col1:

        st.markdown("#### Logistic Regression")

        if lr_image.exists():

            st.image(
                str(lr_image),
                use_container_width=True
            )

        else:
            st.warning("Logistic Regression image unavailable.")

    with col2:

        st.markdown("#### Naive Bayes")

        if nb_image.exists():

            st.image(
                str(nb_image),
                use_container_width=True
            )

        else:
            st.warning("Naive Bayes image unavailable.")

    st.divider()

    st.subheader("Model Insights")

    st.info(
        "Logistic Regression achieved the higher "
        "cross-validation F1-score and was selected "
        "as the final classification model."
    )

    st.warning(
        "The model has a precision of 58.13%. "
        "Some genuine job postings may be incorrectly "
        "flagged as fraudulent."
    )


# -----------------------------------
# TAB 3 - DATASET EXPLORER
# -----------------------------------

with tab3:

    st.subheader("Explore Job Postings")

    col1, col2 = st.columns(2)

    with col1:

        search = st.text_input(
            "Search Job Title",
            placeholder="Enter a job title..."
        )

    with col2:

        category = st.selectbox(
            "Filter by Category",
            ["All", "Genuine", "Fraudulent"]
        )

    filtered_df = df.copy()

    if search:

        filtered_df = filtered_df[
            filtered_df["title"].str.contains(
                search,
                case=False,
                na=False,
                regex=False
            )
        ]

    if category == "Genuine":

        filtered_df = filtered_df[
            filtered_df["fraudulent"] == 0
        ]

    elif category == "Fraudulent":

        filtered_df = filtered_df[
            filtered_df["fraudulent"] == 1
        ]

    st.metric(
        "Matching Records",
        f"{len(filtered_df):,}"
    )

    display_df = filtered_df[[
        "title",
        "location",
        "department",
        "employment_type",
        "fraudulent"
    ]].copy()

    display_df["fraudulent"] = (
        display_df["fraudulent"].map({
            0: "Genuine",
            1: "Fraudulent"
        })
    )

    display_df.columns = [
        "Job Title",
        "Location",
        "Department",
        "Employment Type",
        "Status"
    ]

    st.dataframe(
        display_df,
        use_container_width=True,
        hide_index=True
    )

    csv = display_df.to_csv(
        index=False
    ).encode("utf-8")

    st.download_button(
        label="📥 Download Filtered Dataset",
        data=csv,
        file_name="jobshield_filtered_data.csv",
        mime="text/csv"
    )

st.divider()

st.caption(
    "JobShield | Machine Learning Internship | BICS Global"
)