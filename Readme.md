# Bad Debt Prediction System

## Overview
This project implements an end-to-end machine learning system to predict potential loan defaulters using historical customer data.  
The primary objective is to **maximize recall on defaulters** in order to reduce financial risk, rather than optimizing accuracy alone.

The system is trained on **91,850 customer records** and deployed as an interactive **Streamlit web application** on **AWS EC2** for real-time risk assessment.

---

## Business Problem
Financial institutions incur significant losses when high-risk customers are incorrectly classified as low risk.  
In bad debt scenarios, **false negatives (missed defaulters)** are considerably more costly than false positives.

This project focuses on:
- Early identification of high-risk customers
- Reduction of potential financial losses
- Risk-aware decision support for lending teams

---

## Dataset
- Total records: **91,850**
- Target variable: Loan default (Highly imbalanced)
- Features include:
  - Demographic information  
  - Credit score and risk scores  
  - Behavioral attributes (e.g., frequent credit enquiries)
- Raw data is not shared due to confidentiality; a processed sample is provided

---

## Approach
1. Data cleaning and preprocessing  
2. Exploratory Data Analysis (EDA)  
3. Feature engineering  
4. Model training with class imbalance handling  
5. Threshold tuning to align predictions with business risk  
6. Model evaluation using recall, ROC-AUC, and confusion matrix  

---

## Tech Stack
- Python, NumPy, Pandas
- Scikit-learn, XGBoost
- Streamlit (UI)
- AWS EC2 (Deployment)

---

## Model Optimization
Due to the highly imbalanced target variable, imbalance was handled at the model level.

- Applied **scale_pos_weight** to penalize misclassification of the minority (defaulter) class  
- 'scale_pos_weight' was derived from the ratio of non-defaulters to defaulters  
- This encouraged the model to focus on identifying high-risk customers  

In addition, probability threshold tuning was performed instead of using the default threshold (0.5):

- Final decision threshold: **0.35**
- Objective: Reduce false negatives and improve defaulter recall

---

## Results
- Total defaulters: **1,502**
- Correctly identified defaulters: **1,303**
- **Recall on defaulters: 87%**
- Significant improvement in risk detection compared to baseline models

---

## Why Recall Was Prioritized ?
In credit risk and bad debt prediction, missing a defaulter can result in substantial financial loss, while incorrectly flagging a safe customer carries comparatively lower cost.

Therefore:
- Recall was prioritized over accuracy
- Model decisions were aligned with real-world financial risk rather than purely statistical performance

---

## Deployment
- Frontend: Streamlit  
- Cloud platform: AWS EC2  
- Provides a real-time interface for predicting default risk based on user input  

---
### 🎥 Demo Video

A short screen recording demonstrating the end-to-end prediction flow of the deployed application.

▶️ Watch Demo (Google Drive): https://drive.google.com/drive/folders/1ml90za381-4A-jIZdyIjR6bD4Nrtzs6Z?usp=drive_link
