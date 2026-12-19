import streamlit as st
import pandas as pd
import plotly.express as px

st.set_page_config(
    page_title="Prediction History | JobShield",
    page_icon="📜",
    layout="wide"
)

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

# Sidebar
st.sidebar.title("🛡️ JobShield")

st.sidebar.info(
    "Review your previously analyzed job postings."
)

st.sidebar.markdown("### History Features")

st.sidebar.write("✓ Search predictions")
st.sidebar.write("✓ Filter results")
st.sidebar.write("✓ Download reports")
st.sidebar.write("✓ Clear history")

# Heading
st.markdown(
    '<div class="title">📜 Prediction History</div>',
    unsafe_allow_html=True
)

st.markdown(
    '<div class="subtitle">Track and review your '
    'previous job fraud assessments.</div>',
    unsafe_allow_html=True
)

# Initialize history
if "history" not in st.session_state:
    st.session_state.history = []

# Empty history
if len(st.session_state.history) == 0:

    st.info(
        "No prediction history available yet."
    )

    st.write(
        "Analyze a job posting to see your results here."
    )

    if st.button("🔍 Analyze a Job"):

        st.switch_page("pages/1_Job_Analyzer.py")

else:

    # Convert history to DataFrame
    history_df = pd.DataFrame(
        st.session_state.history
    )

    history_df = history_df.iloc[::-1].reset_index(drop=True)

    # Statistics
    total = len(history_df)

    genuine = (
        history_df["Prediction"] == "Likely Genuine"
    ).sum()

    fraud = (
        history_df["Prediction"] == "Potentially Fraudulent"
    ).sum()

    average_risk = history_df["Risk Score"].mean()

    col1, col2, col3, col4 = st.columns(4)

    col1.metric("Total Predictions", total)

    col2.metric("Likely Genuine", int(genuine))

    col3.metric("Potential Fraud", int(fraud))

    col4.metric(
        "Average Risk Score",
        f"{average_risk:.2f}%"
    )

    st.divider()

    # Prediction distribution
    st.subheader("📊 Prediction Overview")

    chart_data = pd.DataFrame({
        "Category": [
            "Likely Genuine",
            "Potentially Fraudulent"
        ],
        "Count": [genuine, fraud]
    })

    col1, col2 = st.columns(2)

    with col1:

        fig1 = px.pie(
            chart_data,
            names="Category",
            values="Count",
            hole=0.5,
            title="Prediction Distribution",
            color="Category",
            color_discrete_map={
                "Likely Genuine": "#14B8A6",
                "Potentially Fraudulent": "#EF4444"
            }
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

        recent = history_df.head(10).copy()

        recent["Entry"] = [
            f"#{i + 1} {title}"
            for i, title in enumerate(recent["Job Title"])
        ]

        fig2 = px.bar(
            recent,
            x="Entry",
            y="Risk Score",
            color="Prediction",
            title="Recent Job Risk Scores",
            text="Risk Score",
            color_discrete_map={
                "Likely Genuine": "#14B8A6",
                "Potentially Fraudulent": "#EF4444"
            }
        )

        fig2.update_layout(
            template="plotly_dark",
            paper_bgcolor="rgba(0,0,0,0)",
            plot_bgcolor="rgba(0,0,0,0)",
            yaxis_range=[0, 105],
            yaxis_title="Risk Score (%)"
        )

        st.plotly_chart(
            fig2,
            use_container_width=True
        )

    st.divider()

    # Search and filter
    st.subheader("🔍 Search Prediction History")

    col1, col2 = st.columns(2)

    with col1:

        search = st.text_input(
            "Search Job Title",
            placeholder="Enter job title..."
        )

    with col2:

        category = st.selectbox(
            "Filter by Prediction",
            [
                "All",
                "Likely Genuine",
                "Potentially Fraudulent"
            ]
        )

    filtered_df = history_df.copy()

    if search:

        filtered_df = filtered_df[
            filtered_df["Job Title"].str.contains(
                search,
                case=False,
                na=False,
                regex=False
            )
        ]

    if category != "All":

        filtered_df = filtered_df[
            filtered_df["Prediction"] == category
        ]

    st.write(f"Matching Records: {len(filtered_df)}")

    # Display history
    st.dataframe(
        filtered_df,
        use_container_width=True,
        hide_index=True,
        column_config={
            "Risk Score": st.column_config.ProgressColumn(
                "Risk Score (%)",
                min_value=0,
                max_value=100,
                format="%.2f"
            )
        }
    )

    st.divider()

    # Download history
    csv = filtered_df.to_csv(
        index=False
    ).encode("utf-8")

    st.download_button(
        label="📥 Download Prediction History",
        data=csv,
        file_name="jobshield_history.csv",
        mime="text/csv",
        disabled=filtered_df.empty
    )

    # Clear history
    st.subheader("Manage History")

    confirm = st.checkbox(
        "I want to delete all prediction history"
    )

    if st.button(
        "🗑️ Clear History",
        disabled=not confirm
    ):

        st.session_state.history = []
        st.rerun()

st.divider()

st.caption(
    "Prediction history is stored temporarily "
    "for the current browser session."
)