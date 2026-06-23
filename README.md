# 🩺 AI-Powered Clinical Decision Support System for Patient Assessment and Personalized Therapy Recommendations
[screen-capture.webm](https://github.com/user-attachments/assets/b74eac79-4b8f-4d14-a320-08b3e8af82fc)

## 📌 Project Overview

The **AI-Powered Clinical Decision Support System (CDSS)** is an intelligent healthcare platform designed to assist healthcare professionals in patient assessment, clinical decision-making, and personalized therapy recommendations.

The system leverages Artificial Intelligence (AI), Natural Language Processing (NLP), Machine Learning, and Clinical Similarity Analysis to evaluate patient information, retrieve similar historical cases, estimate risk levels, and recommend appropriate therapeutic interventions.

This project demonstrates how AI can enhance clinical workflows, reduce decision-making time, and improve healthcare outcomes through evidence-based recommendations.

---

# 🎯 Project Objectives

The primary objectives of this project are:

* Automate patient assessment processes.
* Support clinical decision-making using AI.
* Retrieve similar patient cases using NLP.
* Generate personalized therapy recommendations.
* Identify patient risk levels.
* Assist healthcare professionals with evidence-based insights.
* Visualize healthcare analytics through an interactive dashboard.
* Generate automated patient assessment reports.

---

# 🚀 Key Features

## Patient Assessment

* Patient Demographics Input
* Symptom Assessment
* Clinical Notes Processing
* Medical History Evaluation
* Risk Classification

## Clinical Decision Support

* Similar Patient Retrieval
* Disease Prediction Assistance
* Department Recommendation
* Risk Stratification
* Evidence-Based Recommendations

## Personalized Therapy Recommendation

* Therapy Planning
* Treatment Suggestions
* Follow-Up Recommendations
* Specialist Referral Suggestions

## Clinical Analytics Dashboard

* Disease Distribution
* Patient Demographics
* Risk Trends
* Therapy Utilization Statistics
* Assessment History

## Report Generation

* Patient Assessment Reports
* Therapy Recommendation Reports
* CSV Export
* PDF Export

---

# 🌍 Problem Statement

Healthcare professionals often face challenges when assessing complex patient cases and determining the most appropriate treatment strategy.

Traditional clinical decision-making depends heavily on physician experience and manual review of historical cases, which can be time-consuming.

This project introduces an AI-powered Clinical Decision Support System that automatically analyzes patient information, retrieves clinically similar cases, and provides personalized therapy recommendations to support healthcare decision-making.

---

# 📊 Dataset Information

## Dataset Name

PMC-Patients Dataset for Clinical Decision Support

## Dataset Source

Kaggle Dataset:

https://www.kaggle.com/datasets/priyamchoksi/pmc-patients-dataset-for-clinical-decision-support

## Dataset Description

The dataset contains:

* Patient Case Summaries
* Clinical Notes
* Medical Conditions
* Patient Similarity Information
* Therapy Recommendations
* Healthcare Outcomes

## Applications

* Clinical Decision Support
* Patient Similarity Retrieval
* Medical NLP
* Personalized Treatment Planning
* Healthcare Analytics

---

# 🔄 System Workflow

```text
Patient Information
        ↓
Data Preprocessing
        ↓
Clinical NLP Processing
        ↓
Feature Extraction
        ↓
Patient Similarity Search
        ↓
Risk Assessment
        ↓
Condition Prediction
        ↓
Therapy Recommendation
        ↓
Report Generation
```

---

# 🧠 Artificial Intelligence Pipeline

## Step 1: Patient Assessment

Input:

* Age
* Gender
* Symptoms
* Clinical Notes

Output:

* Structured Patient Profile

---

## Step 2: NLP Processing

Tasks:

* Text Cleaning
* Tokenization
* Feature Extraction
* Symptom Identification

Techniques:

* TF-IDF
* Clinical Text Processing
* Keyword Analysis

---

## Step 3: Similar Case Retrieval

Algorithms:

* Cosine Similarity
* Nearest Neighbors Search
* Case-Based Reasoning

Purpose:

* Retrieve clinically similar patients
* Compare treatment outcomes

---

## Step 4: Clinical Recommendation Engine

Functions:

* Risk Classification
* Department Recommendation
* Therapy Suggestion
* Follow-Up Planning

---

# 🏥 Dashboard Modules

## 1. Dashboard

Displays:

* Total Patients
* Total Assessments
* Disease Distribution
* Risk Distribution
* Clinical Insights

---

## 2. Patient Assessment

Allows users to:

* Enter patient information
* Submit symptoms
* Add clinical notes
* Generate AI assessment

Outputs:

* Risk Level
* Predicted Condition
* Recommended Department
* Therapy Plan

---

## 3. Similar Cases

Features:

* Similar Patient Retrieval
* Similarity Score Calculation
* Historical Case Comparison

Outputs:

* Similar Patients List
* Similarity Percentages
* Clinical Comparisons

---

## 4. Therapy Recommendation

Provides:

* Personalized Therapy Plans
* Recommended Clinical Department
* Treatment Guidance
* Follow-Up Recommendations

---

## 5. Analytics

Visualizations:

* Disease Distribution Charts
* Patient Age Distribution
* Risk Analysis
* Department Utilization
* Assessment Trends

---

## 6. Reports

Generates:

* Patient Reports
* Clinical Summaries
* Therapy Recommendation Reports
* CSV and PDF Exports

---

## 7. About Project

Contains:

* Project Overview
* Objectives
* Workflow
* Technologies Used

---

# 📂 Project Structure

```text
clinical_decision_support_ai_project/
│
├── app/
│   ├── app.py
│   │
│   ├── pages/
│   │   ├── dashboard.py
│   │   ├── patient_assessment.py
│   │   ├── similar_cases.py
│   │   ├── therapy_recommendation.py
│   │   ├── analytics.py
│   │   ├── reports.py
│   │   └── about.py
│   │
│   ├── components/
│   │   ├── ui.py
│   │   └── data_loader.py
│   │
│   └── assets/
│       └── style.css
│
├── data/
│   ├── raw/
│   ├── processed/
│   └── reports/
│
├── models/
│   ├── clinical_tfidf_vectorizer.pkl
│   └── patient_similarity_model.pkl
│
├── src/
│   ├── preprocess.py
│   ├── train_model.py
│   ├── recommendation_engine.py
│   └── report_generator.py
│
├── outputs/
│   ├── reports/
│   └── analytics/
│
├── docs/
├── notebooks/
├── requirements.txt
├── run_app.bat
└── README.md
```

---

# 🛠 Technologies Used

## Programming Language

* Python

## Frontend

* Streamlit

## Machine Learning

* Scikit-Learn
* Nearest Neighbors

## Natural Language Processing

* TF-IDF Vectorizer
* Clinical Text Similarity
* Cosine Similarity

## Data Processing

* Pandas
* NumPy

## Visualization

* Plotly
* Matplotlib

## Reporting

* ReportLab
* OpenPyXL

---

# 📈 Evaluation Metrics

The system can be evaluated using:

| Metric           | Purpose                     |
| ---------------- | --------------------------- |
| Accuracy         | Classification Performance  |
| Precision        | Positive Prediction Quality |
| Recall           | Detection Coverage          |
| F1 Score         | Balanced Performance        |
| Similarity Score | Patient Matching Quality    |

Expected Performance:

| Metric                       | Expected Range |
| ---------------------------- | -------------- |
| Similarity Accuracy          | 85% – 95%      |
| Recommendation Relevance     | 80% – 90%      |
| Risk Classification Accuracy | 85% – 92%      |

---

# ⚙️ Installation

## Step 1

Clone Repository

```bash
git clone <repository-url>
```

## Step 2

Navigate to Project Folder

```bash
cd clinical_decision_support_ai_project
```

## Step 3

Install Dependencies

```bash
py -m pip install -r requirements.txt
```

---

# 🚀 Train NLP Models

Run:

```bash
py src\train_model.py
```

Generated Models:

```text
clinical_tfidf_vectorizer.pkl
patient_similarity_model.pkl
```

---

# ▶️ Run Dashboard

Execute:

```bash
py -m streamlit run app\app.py
```

Open:

```text
http://localhost:8501
```

---

# 📋 Required Libraries

```text
streamlit
pandas
numpy
scikit-learn
plotly
matplotlib
joblib
reportlab
openpyxl
```

---

# 🎯 Applications

* Clinical Decision Support
* Patient Risk Assessment
* Personalized Therapy Planning
* Healthcare Analytics
* Medical Education
* Clinical Research
* Hospital Decision Support Systems
* Healthcare AI Research

---

# 💡 Benefits

* Faster patient assessment
* Improved decision support
* Personalized therapy recommendations
* Efficient clinical case retrieval
* Enhanced healthcare analytics
* Reduced manual analysis workload

---

# 🔮 Future Enhancements

* Large Language Model Integration
* Retrieval-Augmented Generation (RAG)
* Electronic Health Record Integration
* Medical Literature Recommendation
* Drug Interaction Analysis
* Multi-Disease Prediction
* Voice-Based Clinical Assistant
* Real-Time Patient Monitoring
* Cloud Deployment
* Explainable AI Module

---

# ⚠ Disclaimer

This project is developed for educational and research purposes only.

The generated recommendations are AI-assisted suggestions and should not be considered professional medical advice, diagnosis, or treatment decisions.

Healthcare professionals must always verify recommendations before applying them in real clinical settings.

---

# 👨‍💻 Educational AI Healthcare Project

**AI-Powered Clinical Decision Support System for Patient Assessment and Personalized Therapy Recommendations**

An integrated AI, NLP, and Healthcare Analytics platform designed to demonstrate intelligent clinical decision support, patient similarity retrieval, and personalized therapy recommendation workflows.
