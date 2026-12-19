import streamlit as st

# Page configuration
st.set_page_config(
    page_title="JobShield",
    page_icon="🛡️",
    layout="wide",
    initial_sidebar_state="expanded"
)

# Custom CSS
st.markdown("""
<style>

.stApp {
    background-color: #0B1120;
    color: white;
}

[data-testid="stSidebar"] {
    background-color: #111827;
}

.main-title {
    font-size: 58px;
    font-weight: 800;
    color: #14B8A6;
    text-align: center;
    margin-top: 20px;
}

.subtitle {
    font-size: 22px;
    color: #CBD5E1;
    text-align: center;
    margin-bottom: 35px;
}

.card {
    background-color: #182235;
    padding: 25px;
    border-radius: 16px;
    border: 1px solid #334155;
    text-align: center;
    min-height: 180px;
}

.card h2 {
    color: #2DD4BF;
    font-size: 32px;
}

.card p {
    color: #CBD5E1;
    font-size: 17px;
}

.feature {
    background-color: #182235;
    padding: 22px;
    border-radius: 15px;
    border-left: 5px solid #14B8A6;
    min-height: 170px;
    color: white;
}

.feature h3 {
    color: #2DD4BF;
}

.footer {
    text-align: center;
    color: #94A3B8;
    margin-top: 60px;
    font-size: 14px;
}

div.stButton > button {
    background-color: #14B8A6;
    color: #071521;
    border-radius: 10px;
    font-weight: bold;
    border: none;
    padding: 12px 30px;
}

div.stButton > button:hover {
    background-color: #2DD4BF;
    color: #071521;
}

</style>
""", unsafe_allow_html=True)

# Sidebar
st.sidebar.title("🛡️ JobShield")

st.sidebar.markdown("---")

st.sidebar.info(
    "Machine Learning powered job fraud detection system."
)

st.sidebar.markdown("### Technology Stack")
st.sidebar.write("✓ Python")
st.sidebar.write("✓ Machine Learning")
st.sidebar.write("✓ NLP")
st.sidebar.write("✓ Scikit-learn")
st.sidebar.write("✓ Streamlit")

# Main heading
st.markdown(
    '<div class="main-title">🛡️ JobShield</div>',
    unsafe_allow_html=True
)

st.markdown(
    '<div class="subtitle">Detect Job Scams. Protect Your Future.</div>',
    unsafe_allow_html=True
)

# Introduction
st.markdown("""
<div style="text-align:center; color:#CBD5E1;
font-size:18px; margin-bottom:35px;">
JobShield uses Machine Learning and Natural Language Processing
to identify potentially fraudulent job postings and help
job seekers make informed career decisions.
</div>
""", unsafe_allow_html=True)

# Statistics
col1, col2, col3 = st.columns(3)

with col1:
    st.markdown("""
    <div class="card">
        <h2>17,880</h2>
        <p>Original Job Postings</p>
    </div>
    """, unsafe_allow_html=True)

with col2:
    st.markdown("""
    <div class="card">
        <h2>96.56%</h2>
        <p>Test Accuracy</p>
    </div>
    """, unsafe_allow_html=True)

with col3:
    st.markdown("""
    <div class="card">
        <h2>83.10%</h2>
        <p>Fraud Detection Recall</p>
    </div>
    """, unsafe_allow_html=True)

st.write("")
st.write("")

# Analyze button
left, center, right = st.columns([1, 1, 1])

with center:
    if st.button("🔍 Analyze a Job Posting",
                 use_container_width=True):
        st.switch_page("pages/1_Job_Analyzer.py")

st.divider()

# Features
st.markdown("## Key Features")

col1, col2, col3 = st.columns(3)

with col1:
    st.markdown("""
    <div class="feature">
        <h3>🔍 Job Analysis</h3>
        Analyze job descriptions using
        machine learning algorithms.
    </div>
    """, unsafe_allow_html=True)

with col2:
    st.markdown("""
    <div class="feature">
        <h3>🛡️ Fraud Detection</h3>
        Identify suspicious recruitment
        patterns and potential warning signs.
    </div>
    """, unsafe_allow_html=True)

with col3:
    st.markdown("""
    <div class="feature">
        <h3>📊 Smart Analytics</h3>
        Explore recruitment trends,
        dataset insights and model performance.
    </div>
    """, unsafe_allow_html=True)

st.write("")
st.write("")

# How it works
st.markdown("## How It Works")

step1, step2, step3 = st.columns(3)

with step1:
    st.info("01 — Enter Job Details")

with step2:
    st.info("02 — ML Model Analysis")

with step3:
    st.info("03 — Receive Risk Assessment")

st.divider()

st.caption(
    "JobShield is an educational ML prototype. "
    "Always verify employers independently."
)

# Footer
st.markdown("""
<div class="footer">
    Developed by Monisha SL | BICS Global ML Internship
    <br><br>
    © 2026 JobShield
</div>
""", unsafe_allow_html=True)