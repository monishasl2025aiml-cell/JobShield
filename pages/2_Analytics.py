from pathlib import Path
import json
import pandas as pd
import plotly.express as px
import streamlit as st

st.set_page_config(page_title="Analytics | JobShield", page_icon="📊", layout="wide")
st.markdown("""
<style>

h1 {
    color: #2DD4BF !important;
    font-weight: 800 !important;
}

h2, h3 {
    color: #F1F5F9 !important;
}

[data-testid="stMetric"] {
    background-color: #182235;
    padding: 22px;
    border-radius: 16px;
    border: 1px solid #334155;
    transition: all 0.3s ease;
}

[data-testid="stMetric"]:hover {
    transform: translateY(-4px);
    border-color: #14B8A6;
    box-shadow: 0px 5px 20px rgba(20,184,166,0.15);
}

[data-testid="stMetricValue"] {
    color: #2DD4BF !important;
    font-weight: 700;
}

[data-testid="stMetricLabel"] {
    color: #CBD5E1 !important;
}

[data-testid="stPlotlyChart"] {
    background-color: #111827;
    border-radius: 16px;
    padding: 12px;
    border: 1px solid #253247;
}

.stTabs [data-baseweb="tab"] {
    font-size: 16px;
    font-weight: 600;
    padding: 14px 20px;
}

.stTabs [aria-selected="true"] {
    color: #2DD4BF !important;
}

</style>
""", unsafe_allow_html=True)
root = Path(__file__).resolve().parents[1]
assets = root / "assets"
teal, red = "#2DD4BF", "#FF7878"
st.sidebar.title("🛡️ JobShield")
st.sidebar.caption("Explore recruitment patterns and model performance.")
st.title("📊 Analytics Dashboard")
st.caption("Dataset charts use the original Kaggle labels. Model scores use the cleaned test set.")

def chart(fig):
    fig.update_layout(margin=dict(l=10,r=15,t=45,b=15), height=365,
                      paper_bgcolor="rgba(0,0,0,0)", plot_bgcolor="rgba(0,0,0,0)")
    st.plotly_chart(fig, width="stretch")

summary = assets / "analytics.json"
data = json.loads(summary.read_text(encoding="utf-8")) if summary.exists() else None
if data:
    total, fraud = data["total"], data["fraud"]
    for col, name, value in zip(st.columns(4),
        ["Total jobs","Genuine","Fraudulent","Fraud rate"],
        [f"{total:,}",f"{total-fraud:,}",f"{fraud:,}",f"{fraud/total:.2%}"]):
        col.metric(name, value)

overview, performance, explorer = st.tabs(["Dataset Insights","Model Performance","Dataset Explorer"])
with overview:
    if not data:
        st.warning("Generate assets/analytics.json with python build_analytics.py and include it in GitHub.")
    else:
        left,right = st.columns([2,3])
        with left:
            chart(px.pie(names=["Genuine","Fraudulent"], values=[total-fraud,fraud],
                         title="Original job labels", hole=.62, color_discrete_sequence=[teal,red]))
        with right:
            titles = pd.Series(data["titles"], dtype=int).sort_values()
            if not titles.empty:
                chart(px.bar(x=titles.values, y=titles.index, orientation="h",
                             title="Most common job titles", labels={"x":"Postings","y":""},
                             color_discrete_sequence=[teal]))
        st.subheader("Employment types")
        groups = pd.DataFrame(data["employment"])
        groups["Genuine"] = groups.Total - groups.Fraud
        groups["Fraud rate"] = groups.Fraud / groups.Total
        mode = st.radio("Compare by", ["Job count","Fraud rate"], horizontal=True)
        if mode == "Job count":
            chart(px.bar(groups,x="Type",y=["Genuine","Fraud"],barmode="group",
                         color_discrete_map={"Genuine":teal,"Fraud":red},
                         labels={"value":"Postings","variable":"Label"}))
        else:
            chart(px.bar(groups,x="Type",y="Fraud rate",hover_data=["Total","Fraud"],
                         color_discrete_sequence=[red]).update_yaxes(tickformat=".1%"))
            st.caption("Hover to check sample sizes. Rates from small groups can vary widely.")

with performance:
    path = root / "models" / "model_results.csv"
    if path.exists():
        results = pd.read_csv(path).set_index("Model")
        metrics = ["Accuracy","Precision","Recall","F1 Score"]
        selected = st.selectbox("Inspect a model", results.index.tolist())
        for col,key in zip(st.columns(4), metrics):
            col.metric(key, f"{results.loc[selected,key]:.2%}")
        st.caption("Precision, recall and F1 measure detection of fraudulent jobs. Accuracy covers both classes.")
        chart(px.bar(results[metrics].T,barmode="group",title="Test scores by model",
                     color_discrete_sequence=[teal,"#A99BFF"]).update_yaxes(tickformat=".0%",range=[0,1.05]))
        st.dataframe(results[metrics].map(lambda x: f"{x:.2%}") if hasattr(results,"map")
                     else results[metrics].round(4))
    else:
        st.warning("Missing models/model_results.csv. Run the notebook's results export cell.")
    for col,name,label in zip(st.columns(2),["lr","nb"],["Logistic Regression","Naive Bayes"]):
        image = assets / f"{name}_confusion_matrix.png"
        if image.exists():
            col.image(str(image),caption=label)
        else:
            col.caption(f"{label} confusion matrix unavailable.")

with explorer:
    st.subheader("Search individual postings")
    local = root / "dataset" / "fake_job_postings.csv"
    source = local if local.exists() else None
    if source is None:
        st.caption("Only individual records need the original CSV. The charts above are available without it.")
        st.link_button("Get the original Kaggle dataset","https://www.kaggle.com/datasets/shivamb/real-or-fake-fake-jobposting-prediction")
        source = st.file_uploader("Upload fake_job_postings.csv", type=["csv"])
    if source is not None:
        try:
            cols = ["title","location","department","employment_type","fraudulent"]
            rows = pd.read_csv(source,usecols=cols,dtype=str).fillna("")
            if rows.empty or not rows.fraudulent.isin(["0","1"]).all():
                raise ValueError
        except (ValueError, UnicodeError):
            st.error("Choose the original job postings CSV with labels 0 and 1.")
        else:
            rows["Status"] = rows.pop("fraudulent").map({"0":"Genuine","1":"Fraudulent"})
            query = st.text_input("Search job title").strip()
            label = st.selectbox("Category",["All","Genuine","Fraudulent"])
            rows = rows[rows.title.str.contains(query,case=False,regex=False)]
            if label != "All":
                rows = rows[rows.Status == label]
            st.caption(f"{len(rows):,} matching records")
            st.dataframe(rows,hide_index=True)
            safe = rows.replace(r"^(\s*[=+@-])",r"'\1",regex=True)
            st.download_button("Download filtered CSV",safe.to_csv(index=False).encode("utf-8-sig"),
                               "jobshield_filtered.csv","text/csv",disabled=rows.empty)
