-- =====================================
-- FILE: 01_data_cleaning.sql
-- PURPOSE: Clean raw telecom churn data
-- =====================================

-- Step 1: Create cleaned customer table
CREATE OR REPLACE TABLE telco_churn.customers_clean AS
SELECT
  customerID AS customer_id,
  gender,
  SeniorCitizen AS senior_citizen,
  Partner,
  Dependents,
  tenure,
  Contract,
  PaymentMethod AS payment_method,
  MonthlyCharges AS monthly_charges,
  TotalCharges AS total_charges,
  CASE
    WHEN Churn = 'Yes' THEN 1
    ELSE 0
  END AS churned_customer
FROM telco_churn.customers_raw;

-- Step 2: Create tenure buckets for analysis
ALTER TABLE telco_churn.customers_clean
ADD COLUMN tenure_group STRING;

UPDATE telco_churn.customers_clean
SET tenure_group = CASE
  WHEN tenure < 6 THEN '0–5 months'
  WHEN tenure BETWEEN 6 AND 12 THEN '6–12 months'
  WHEN tenure BETWEEN 13 AND 24 THEN '13–24 months'
  ELSE '24+ months'
END;

