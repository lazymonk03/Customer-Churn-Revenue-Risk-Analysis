import pandas as pd

# -----------------------------
# 1. Load Dataset
# -----------------------------
df = pd.read_csv("customers_clean.csv")

print("✅ Dataset loaded successfully")
print("Rows:", df.shape[0])
print("Columns:", df.shape[1])
print("\nColumn Names:")
print(df.columns.tolist())
print("\nSample Data:")
print(df.head())

# -----------------------------
# 2. Basic Data Cleaning
# -----------------------------

# Convert TotalCharges to numeric (important)
df['TotalCharges'] = pd.to_numeric(df['TotalCharges'], errors='coerce')

# Handle missing values
df['TotalCharges'].fillna(0, inplace=True)

# -----------------------------
# 3. Churn Flag (Binary)
# -----------------------------
df['churn_flag'] = df['Churn'].map({'Yes': 1, 'No': 0})

# -----------------------------
# 4. Churn Risk Scoring
# -----------------------------
# Business Logic:
# - Low tenure customers are risky
# - Month-to-month plans churn more
# - High monthly charges increase churn risk

df['churn_risk_score'] = (
    (df['tenure'] < 6).astype(int) * 0.4 +
    (df['Contract'] == 'Month-to-month').astype(int) * 0.3 +
    (df['MonthlyCharges'] > 70).astype(int) * 0.3
)

# -----------------------------
# 5. Risk Buckets
# -----------------------------
df['risk_level'] = pd.cut(
    df['churn_risk_score'],
    bins=[-1, 0.3, 0.6, 1.0],
    labels=['Low', 'Medium', 'High']
)

# -----------------------------
# 6. Customer Lifetime Value (CLV)
# -----------------------------
# Simple CLV Proxy:
# Monthly Charges × Tenure

df['estimated_clv'] = df['MonthlyCharges'] * df['tenure']

# -----------------------------
# 7. Revenue at Risk
# -----------------------------
# Only churned or high-risk customers contribute

df['revenue_at_risk'] = df.apply(
    lambda x: x['estimated_clv'] if (x['risk_level'] == 'High') else 0,
    axis=1
)

# -----------------------------
# 8. Summary Metrics (Console Output)
# -----------------------------
print("\n📊 Key Metrics")
print("Total Customers:", len(df))
print("Churn Rate (%):", round(df['churn_flag'].mean() * 100, 2))
print("High Risk Customers:", (df['risk_level'] == 'High').sum())
print("Total Revenue at Risk:", round(df['revenue_at_risk'].sum(), 2))

# -----------------------------
# 9. Save Output for Power BI
# -----------------------------
output_file = "customers_with_risk.csv"
df.to_csv(output_file, index=False)

print(f"\n✅ File saved successfully: {output_file}")
print("➡️ Ready for Power BI dashboarding")

