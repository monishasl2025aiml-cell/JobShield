import streamlit as st
from datetime import datetime
from preprocessing import predict_job, detect_keywords

st.set_page_config(
    page_title="Job Analyzer | JobShield",
    page_icon="🛡️",
    layout="wide"
)

# Custom styling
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
    margin-bottom: 25px;
}

[data-testid="stMetric"] {
    background-color: #182235;
    padding: 20px;
    border-radius: 15px;
    border: 1px solid #334155;
}

div.stButton > button {
    background-color: #14B8A6;
    color: #071521;
    font-weight: bold;
    border-radius: 10px;
    border: none;
    min-height: 50px;
}

div.stButton > button:hover {
    background-color: #2DD4BF;
    color: #071521;
}

</style>
""", unsafe_allow_html=True)

# Sidebar
st.sidebar.title("🛡️ JobShield")

st.sidebar.info(
    "Analyze job opportunities before applying."
)

st.sidebar.markdown("### Model Information")
st.sidebar.write("Algorithm: Logistic Regression")
st.sidebar.write("Feature Extraction: TF-IDF")
st.sidebar.write("Test Accuracy: 96.56%")

# Heading
st.markdown(
    '<div class="title">🔍 Job Analyzer</div>',
    unsafe_allow_html=True
)

st.markdown(
    '<div class="subtitle">Enter job details to assess '
    'potential recruitment fraud.</div>',
    unsafe_allow_html=True
)

# Initialize history
if "history" not in st.session_state:
    st.session_state.history = []

col1, col2 = st.columns([2, 1])

with col1:

    st.subheader("Job Details")

    title = st.text_input(
        "Job Title",
        placeholder="Example: Machine Learning Intern"
    )

    company = st.text_area(
        "Company Profile",
        placeholder="Enter company information...",
        height=120
    )

    description = st.text_area(
        "Job Description",
        placeholder="Paste the complete job description here...",
        height=250
    )

    analyze = st.button(
        "🛡️ Analyze Job",
        use_container_width=True
    )

with col2:

    st.subheader("⚠️ Common Warning Signs")

    st.warning("Requests for upfront payments")

    st.warning("Guaranteed job offers")

    st.warning("Unrealistic salary promises")

    st.warning("Requests for banking details")

    st.warning("Selection without an interview")

    st.info(
        "Provide complete job details for a more "
        "informative assessment."
    )

# Prediction
if analyze:

    if not title.strip() or not description.strip():

        st.error(
            "Please enter the job title and description."
        )

    else:

        with st.spinner("Analyzing job posting..."):

            prediction, risk = predict_job(
                title, company, description
            )

            keywords = detect_keywords(
                title + " " + company + " " + description
            )

        if prediction is None:
            st.warning(
                "Insufficient recognizable text. "
                "Please provide a detailed job description."
            )
            st.stop()

        st.divider()

        st.header("📋 Analysis Results")

        if prediction == 1:

            result = "Potentially Fraudulent"

            st.error(
                "🚨 Potentially Fraudulent Job Detected"
            )

        else:

            result = "Likely Genuine"

            st.success(
                "✅ ML Prediction: Likely Genuine"
            )

        metric1, metric2, metric3 = st.columns(3)

        with metric1:
            st.metric(
                "ML Risk Score",
                f"{risk:.2f}%"
            )

        with metric2:
            st.metric(
                "Flagged Phrases",
                len(keywords)
            )

        with metric3:
            st.metric(
                "Model",
                "Logistic Regression"
            )

        st.write("### Fraud Risk Score")

        st.progress(float(risk / 100))

        st.caption(
            "This model score is an estimate and has "
            "not been calibrated as a real-world probability."
        )

        # Keyword detection
        st.subheader("🔎 Suspicious Phrase Detection")

        if keywords:

            for word in keywords:
                st.warning(f"⚠️ {word.title()}")

            st.warning(
                "Review these phrases in context, "
                "even if the ML prediction is favorable."
            )

        else:

            st.info("No listed suspicious phrases detected.")

        # Recommendations
        st.subheader("💡 Recommendations")

        if prediction == 1 or keywords:

            st.warning(
                "Verify the employer independently "
                "before proceeding."
            )

            st.write("• Check the official company website.")
            st.write("• Avoid paying recruitment fees.")
            st.write("• Verify the recruiter's identity.")
            st.write("• Protect sensitive personal information.")

        else:

            st.info(
                "No additional warning signs were identified. "
                "Always verify the employer before applying."
            )

        # Save prediction history
        st.session_state.history.append({

            "Date": datetime.now().strftime(
                "%d-%m-%Y %H:%M"
            ),

            "Job Title": title,
            "Prediction": result,
            "Risk Score": risk,
            "Flagged Phrases": len(keywords)

        })

        st.divider()

        st.caption(
            "JobShield is an educational machine learning "
            "prototype and cannot guarantee job authenticity."
        )