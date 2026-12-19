import streamlit as st

st.set_page_config(
    page_title="About | JobShield",
    page_icon="ℹ️",
    layout="wide"
)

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

st.sidebar.title("🛡️ JobShield")

st.sidebar.info(
    "Machine Learning powered recruitment fraud detection."
)

st.markdown(
    '<div class="title">🛡️ About JobShield</div>',
    unsafe_allow_html=True
)

st.markdown(
    '<div class="subtitle">Making online job searching safer '
    'through Machine Learning.</div>',
    unsafe_allow_html=True
)

st.subheader("Project Overview")

st.write("""
JobShield is a machine learning-based web application
designed to identify potentially fraudulent job postings.

The application uses Natural Language Processing and
classification algorithms to analyze recruitment
advertisements and identify suspicious patterns.
""")

st.divider()

st.subheader("🎯 Project Objectives")

st.write("✓ Identify potentially fraudulent job postings.")
st.write("✓ Detect suspicious recruitment phrases.")
st.write("✓ Provide an ML-based risk score.")
st.write("✓ Help students and job seekers make informed decisions.")
st.write("✓ Provide interactive recruitment analytics.")

st.divider()

st.subheader("⚙️ How JobShield Works")

col1, col2, col3 = st.columns(3)

with col1:
    st.info("01 — Job Details Collection")

with col2:
    st.info("02 — Text Preprocessing")

with col3:
    st.info("03 — TF-IDF Vectorization")

col4, col5, col6 = st.columns(3)

with col4:
    st.info("04 — ML Classification")

with col5:
    st.info("05 — Risk Assessment")

with col6:
    st.info("06 — Result Generation")

st.divider()

st.subheader("📊 Model Performance")

col1, col2, col3, col4 = st.columns(4)

col1.metric("Accuracy", "96.56%")
col2.metric("Precision", "58.13%")
col3.metric("Recall", "83.10%")
col4.metric("F1 Score", "68.41%")

st.divider()

st.subheader("💻 Technologies Used")

col1, col2 = st.columns(2)

with col1:

    st.markdown("#### Machine Learning")

    st.write("• Python")
    st.write("• Scikit-learn")
    st.write("• Logistic Regression")
    st.write("• Multinomial Naive Bayes")
    st.write("• TF-IDF Vectorization")
    st.write("• Joblib")

with col2:

    st.markdown("#### Development and Visualization")

    st.write("• Streamlit")
    st.write("• Pandas")
    st.write("• NumPy")
    st.write("• Matplotlib")
    st.write("• Seaborn")
    st.write("• Plotly")

st.divider()

st.subheader("📁 Dataset Information")

st.write("Dataset: Real or Fake? Fake Job Posting Prediction")
st.write("Source: Kaggle")
st.write("Original Records: 17,880")
st.write("Genuine Jobs: 17,014")
st.write("Fraudulent Jobs: 866")

st.link_button(
    "View Dataset",
    "https://www.kaggle.com/datasets/shivamb/real-or-fake-fake-jobposting-prediction"
)

st.divider()

st.subheader("🚀 Future Enhancements")

st.write("• Real-time job portal integration")
st.write("• Browser extension")
st.write("• Deep learning-based classification")
st.write("• Multilingual job analysis")
st.write("• Persistent prediction history")
st.write("• Automated employer verification")

st.divider()

st.subheader("👩‍💻 Developer")

st.markdown("""
**Monisha SL**

B.Tech Artificial Intelligence and Machine Learning

Rajalakshmi Engineering College

Machine Learning Intern — BICS Global
""")

st.divider()

st.warning(
    "JobShield is an educational machine learning prototype. "
    "Predictions may contain errors and should be supported "
    "by independent employer verification."
)

st.caption("© 2026 JobShield | Developed by Monisha SL")