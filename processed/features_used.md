# Features Used for Model Training

This document lists the cleaned and selected features used to train the
**Bad Debt Prediction System**. Feature names were renamed for clarity and
readability. Only features contributing to model performance are included.

---

## Target Variable

| Feature | Description |
|--------|-------------|
| Target | Binary outcome indicating **Good Debt (0)** or **Bad Debt (1)** |

---

## Customer Identifier

| Feature | Description |
|--------|-------------|
| Customer ID | Unique identifier for each customer (**excluded from model training**) |

---

## Core Risk & Credit Scores

| Feature | Description |
|--------|-------------|
| Risk Score | Composite risk score representing customer creditworthiness |
| Credit Score | Numeric credit score |
| Credit Score Card | Categorical scorecard framework used for risk segmentation |

---

## Bureau Enquiries & Credit Behavior

| Feature | Description |
|--------|-------------|
| Bureau Enquiries in last 12 months | Number of bureau credit enquiries in the last 12 months |
| Enquiries – 6 month | Credit enquiries in the last 6 months |
| Enquiries – 12 month | Credit enquiries in the last 12 months |

---

## Default & Delinquency Indicators

| Feature | Description |
|--------|-------------|
| Bureau default | Indicator of bureau-reported default presence |
| Default amount | Total outstanding amount currently in default |
| No of Default in 12 months | Count of defaults in the last 12 months |
| Negative impact on credit report | Count of derogatory credit report entries |

---

## Payment Behavior

| Feature | Description |
|--------|-------------|
| Late payment by 30 Days – Last 12 months | Late payments exceeding 30 days in the last 12 months |
| Late payment +30 Days – 24 Month | Late payments exceeding 30 days in the last 24 months |
| CC Payment fail | Number of failed credit card payments |
| PL Payment fail | Number of failed personal loan payments |

---

## Demographics & Profile Attributes

| Feature | Description |
|--------|-------------|
| Licence Availability | Indicates whether a valid driving license is available |
| Residential status | Customer’s residential category (own/rent/other) |
| Residential status 1 | Encoded residential ownership status |
| Occupation status | Encoded occupation category |

---

## Additional Behavioral Metrics

| Feature | Description |
|--------|-------------|
| NO_MONTHS_VCR228 | Bureau-derived behavioral frequency indicator |
| NO_SUM_VCR053 | Aggregated bureau-based credit behavior metric |
| NO_MONTHS_VCR258 | Bureau-derived behavioral duration metric |

---

## Notes

- Features were selected based on **domain relevance**, **completeness**, and
  **predictive power**
- Categorical variables were encoded during preprocessing
- Numerical features were scaled for linear models
- Missing values were handled prior to model training
- Customer identifiers were excluded from modeling to prevent data leakage