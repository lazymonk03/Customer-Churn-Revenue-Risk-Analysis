# Customer Churn & Revenue Risk Analysis
**End-to-End Analytics Case Study (SQL · Python · Power BI · BigQuery)**

---

## 📍 Business Context
The business operates a **subscription-based telecom model** with recurring monthly revenue.  
Customer churn directly impacts **revenue predictability, customer lifetime value (CLV), and growth planning**.

Leadership observed rising churn but lacked clarity on:
- Which customers were at risk
- Why churn was occurring
- How much revenue was exposed

---

## 🎯 Business Problem
How can the business identify churn drivers, segment high-risk customers, and prioritize retention efforts to protect recurring revenue?

---

## 🧠 Analytical Framework
This project follows the **Google Data Analytics (GDA) framework**:

| Phase | Objective |
|-----|----------|
| ASK | Define churn problem & success metrics |
| PREPARE | Ingest and profile telecom data |
| PROCESS | Clean & transform data using SQL |
| ANALYZE | Identify churn drivers & revenue risk |
| SHARE | Build executive dashboards in Power BI |
| ACT | Recommend actions & quantify financial impact |

---

## 🗂 Data Overview
- Dataset: Public Telecom Customer Churn dataset
- Records: ~7,000 customers
- Key fields: tenure, contract, payment method, charges, churn

Raw data is not uploaded to avoid large file sizes.

---

## 🛠 Tools & Technologies

| Tool | Purpose |
|----|--------|
| Google BigQuery | Data storage, cleaning & modeling |
| SQL | Feature engineering & analytics views |
| Python (pandas) | Rule-based churn risk scoring |
| Power BI (Desktop/Web) | Dashboards & decision support |
| GitHub | Version control & documentation |

---

## 🔧 Data Processing (PROCESS)
- Cleaned raw customer data using SQL
- Standardized churn flag and revenue fields
- Created tenure buckets and analytics-ready features
- Built a Power BI–ready view in BigQuery

---

## 🔍 Key Insights (ANALYZE)

### 1️⃣ Early Tenure Drives Churn
Customers in the **first 0–5 months** show the highest churn rates, indicating onboarding and expectation gaps.

### 2️⃣ Month-to-Month Contracts Are High Risk
Customers without long-term commitment churn significantly more than contract-based customers.

### 3️⃣ High-Risk Customers Drive Disproportionate Revenue Loss
A small percentage of customers contribute a **large share of monthly revenue at risk**.

### 4️⃣ Payment Behavior Signals Churn
Certain payment methods correlate with higher churn, suggesting operational friction.

---

## 📊 Dashboards (SHARE)
Power BI dashboards include:
- Executive Overview (KPIs & churn trends)
- Churn Deep Dive (drill-down by tenure → contract → payment)
- Customer Risk Segmentation (operational table with slicers)
- Customer Drill-Through (individual customer view)

Dashboards are designed for **decision-making**, not decoration.

---

## 🎯 Recommended Actions (ACT)
- Early-tenure retention program (first 6 months)
- Contract upgrade incentives for high-risk customers
- Revenue-weighted retention prioritization
- Payment method optimization (auto-pay nudges)

---

## 💰 Financial Impact (USD)
**Assumptions**
- Currency: USD ($)
- Monthly recurring revenue basis
- Conservative save rate: 15% of high-risk customers

**Estimated Impact**
- Monthly revenue at risk: ~$91K
- Annual revenue saved: ~$164K
- Net annual benefit (after cost): ~$113K

---

## 📁 Repository Structure
├── data/
│ ├── raw/
│ └── processed/
├── sql/
│ ├── 01_data_cleaning.sql
│ └── 02_analytics_view.sql
├── python/
│ └── churn_risk_scoring.py
├── powerbi/
│ └── dashboard_screenshots/
├── presentation/
│ └── Consultant_Grade_Churn_Analytics_Template.pptx
└── README.md

---

## 📌 Disclaimer
All insights and financial estimates are **directional**, based on sample data, and intended for **strategic demonstration only**.

