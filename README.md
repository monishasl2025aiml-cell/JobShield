# 🛡️ JobShield

### Fake Job Posting Detection Using Machine Learning and NLP

Detect Job Scams. Protect Your Future.

JobShield is a machine learning-powered web application designed
to identify potentially fraudulent job postings using Natural
Language Processing and classification algorithms.

Developed as part of my Machine Learning Internship at BICS Global.

---

## 📌 Problem Statement

The increasing number of fraudulent job advertisements creates
challenges for students, fresh graduates and job seekers.

JobShield aims to identify suspicious recruitment patterns,
assess fraud risk and help users make informed decisions
before applying for job opportunities.

---

## 🚀 Features

- Machine learning-based job fraud detection
- Fraud risk score generation
- Suspicious keyword detection
- Interactive analytics dashboard
- Model performance comparison
- Job posting search and filtering
- Session-based prediction history
- CSV report downloads
- Dark-themed user interface

---

## 🛠️ Technology Stack

| Technology | Purpose |
|-----------|---------|
| Python | Programming language |
| Streamlit | Web application |
| Pandas | Data processing |
| NumPy | Numerical operations |
| Scikit-learn | Machine learning |
| TF-IDF | Feature extraction |
| Matplotlib | Data visualization |
| Seaborn | Statistical visualization |
| Plotly | Interactive charts |
| Joblib | Model storage |

---

## 📊 Dataset Information

Dataset — Real / Fake Job Posting Prediction

Source — Kaggle, published by Shivam Bansal

[View Dataset](https://www.kaggle.com/datasets/shivamb/real-or-fake-fake-jobposting-prediction)

| Category | Count |
|----------|------:|
| Total Job Postings | 17,880 |
| Genuine Jobs | 17,014 |
| Fraudulent Jobs | 866 |
| Fraud Percentage | 4.84% |

---

## 🤖 Machine Learning Algorithms

Two classification algorithms were trained and evaluated.

- Logistic Regression
- Multinomial Naive Bayes

Logistic Regression was selected based on its higher
five-fold cross-validation F1-score.

## 📈 Model Performance

| Evaluation Metric | Result |
|-------------------|-------:|
| Accuracy | 96.56% |
| Precision | 58.13% |
| Recall | 83.10% |
| F1 Score | 68.41% |

Precision, recall and F1-score refer to the fraudulent class
on the held-out test dataset.

---

## ⚙️ Machine Learning Workflow

1. Dataset collection
2. Exploratory data analysis
3. Data cleaning and preprocessing
4. Feature selection
5. Train-test splitting
6. TF-IDF vectorization
7. Model training
8. Cross-validation
9. Model evaluation
10. Streamlit integration

---

## 💻 Installation and Execution

### Clone the repository

```bash
git clone https://github.com/monishasl2025aiml-cell/JobShield.git
```

### Navigate to the project

```bash
cd JobShield
```

### Create a virtual environment

```bash
python -m venv venv
```

### Activate the environment on Windows CMD

```cmd
venv\Scripts\activate.bat
```

### Install dependencies

```bash
python -m pip install -r requirements.txt
```

### Configure the dataset

Download the dataset from the Kaggle link above.

Create a folder named `dataset` and place
`fake_job_postings.csv` inside it to enable the Analytics page.

### Run the application

```bash
python -m streamlit run Home.py
```

---

## 📉 Model Evaluation Visualizations

### Model Comparison

![Model Comparison](assets/model_comparison.png)

### Logistic Regression Confusion Matrix

![Logistic Regression](assets/lr_confusion_matrix.png)

### Naive Bayes Confusion Matrix

![Naive Bayes](assets/nb_confusion_matrix.png)

---

## 🔮 Future Enhancements

- Deep learning-based fraud detection
- Multilingual job posting analysis
- Browser extension integration
- Persistent database storage
- Automated employer verification
- Improved prediction precision

---

## 👩‍💻 Developer

**Monisha SL**

B.Tech Artificial Intelligence and Machine Learning

Rajalakshmi Engineering College

Machine Learning Intern at BICS Global

[GitHub Profile](https://github.com/monishasl2025aiml-cell)

---

## ⚠️ Disclaimer

JobShield is an educational machine learning prototype.
Predictions may contain false positives and false negatives.
Risk scores are not calibrated real-world fraud probabilities.
Users should independently verify employment opportunities.