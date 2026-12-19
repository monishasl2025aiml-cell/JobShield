import joblib
import streamlit as st
from pathlib import Path

BASE_DIR = Path(__file__).resolve().parent


@st.cache_resource
def load_models():

    model = joblib.load(
        BASE_DIR / "models" / "model.pkl"
    )

    vectorizer = joblib.load(
        BASE_DIR / "models" / "vectorizer.pkl"
    )

    return model, vectorizer


def preprocess_text(title, company, description):

    text = title + " " + company + " " + description

    text = text.lower()

    text = " ".join(text.split())

    return text


def predict_job(title, company, description):

    model, vectorizer = load_models()

    text = preprocess_text(
        title, company, description
    )

    vector = vectorizer.transform([text])

    if vector.nnz == 0:
        return None, None

    prediction = model.predict(vector)[0]

    probability = model.predict_proba(vector)[0][1]

    return int(prediction), round(probability * 100, 2)


def detect_keywords(text):

    suspicious_keywords = [
        "registration fee",
        "no interview",
        "immediate selection",
        "pay upfront",
        "security deposit",
        "guaranteed income",
        "easy money",
        "earn money fast",
        "no experience required",
        "processing fee",
        "limited seats",
        "guaranteed job",
        "joining fee",
        "training fee",
        "instant hiring",
        "investment required",
        "pay to apply",
        "send bank details"
    ]

    text = " ".join(text.lower().split())

    detected = []

    for keyword in suspicious_keywords:
        if keyword in text:
            detected.append(keyword)

    return detected