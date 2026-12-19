# JobShield

[**Try the live Job Analyzer**](https://jobshield-ai-monisha.streamlit.app/Job_Analyzer) · [Explore the dashboard](https://jobshield-ai-monisha.streamlit.app/Analytics) · [Home](https://jobshield-ai-monisha.streamlit.app/)

JobShield helps students and job seekers review job advertisements for signs of recruitment fraud. Paste a job title, company profile and description to see a model score and a separate list of phrases worth checking.

## Try a sample posting

Enter **Online Data Entry Executive** as the title and paste this fictional description.

> Immediate selection. No interview required. Pay a registration fee of Rs. 2,500 to confirm your position.

Look for the payment and interview warnings. The phrase checker uses predefined rules, so a warning can appear even when the classifier gives a low score. The score is uncalibrated and cannot establish whether an employer is genuine.

## What the app does

- **Job Analyzer** combines the three text fields and scores them using a trained classifier.
- **Analytics** displays dataset summaries and compares two models without requiring a CSV upload. Searching individual job records requires the original CSV.
- **Prediction History** lets you search, filter, download or clear results from the current session. Refreshing the browser may reset history.

## Model evaluation

The [original Kaggle dataset](https://www.kaggle.com/datasets/shivamb/real-or-fake-fake-jobposting-prediction) contains 17,880 postings, including 866 labelled fraudulent (4.84%). Predicting every original posting as genuine would score 95.16% accuracy while missing every fraud. This is why the project uses fraud-class F1 for model selection.

After cleaning and removing repeated postings, the notebook uses a stratified 80/20 split. TF-IDF converts individual words and word pairs into up to 10,000 features. Five-fold cross-validation on the training set gave Logistic Regression a mean fraud F1 of **0.6799**, compared with **0.6506** for Multinomial Naive Bayes.

### Logistic Regression on the held-out test set

| Metric | Result |
|---|---:|
| Overall accuracy | 96.56% |
| Fraud precision | 58.13% |
| Fraud recall | 83.10% |
| Fraud F1 | 68.41% |

The model caught about 83 of every 100 fraudulent postings in the test set. About 58 of every 100 alerts matched a fraud label. False alarms and missed cases are both possible.

## Run locally

Use Python in a virtual environment. These commands are for Windows Command Prompt.

```cmd
git clone https://github.com/monishasl2025aiml-cell/JobShield.git
cd JobShield
python -m venv venv
venv\Scripts\activate.bat
python -m pip install -r requirements.txt
python -m streamlit run Home.py
```

The app uses the saved classifier and TF-IDF vectorizer in `models/`. Only load model files from a trusted source.

## Rebuild analytics or reproduce training

1. Download and extract the [Kaggle dataset](https://www.kaggle.com/datasets/shivamb/real-or-fake-fake-jobposting-prediction). Place the file at `dataset/fake_job_postings.csv`.
2. Run `python build_analytics.py` to regenerate `assets/analytics.json`. The dashboard uses this summary for the original dataset charts.
3. For training, install notebook tools with `python -m pip install jupyter ipykernel`. Open `notebooks/analysis.ipynb`, select the project environment and run the cells in order. The export cells replace the saved model, vectorizer and evaluation files.

## 📸 Application Screenshots

### 🏠 Homepage

![JobShield Homepage](screenshots/homepage.png)

### 🚨 Potentially Fraudulent Job Detection

![Fraud Detection](screenshots/fraud.png)

### ✅ Likely Genuine Job Detection

![Genuine Detection](screenshots/genuine.png)

### 📊 Analytics Dashboard

![Analytics Dashboard](screenshots/analytics.png)

### 📜 Prediction History

![Prediction History](screenshots/history.png)

---

## Author

**Monisha SL** · B.Tech Artificial Intelligence and Machine Learning, Rajalakshmi Engineering College

Developed during the Machine Learning internship at BICS Global.
