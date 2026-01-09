-- =====================================
-- FILE: 02_analytics_view.sql
-- PURPOSE: Create Power BI ready view
-- =====================================

CREATE OR REPLACE VIEW telco_churn.vw_powerbi_churn AS
SELECT
  c.customer_id,
  c.tenure,
  c.tenure_group,
  c.Contract AS contract,
  c.payment_method,
  c.monthly_charges,
  c.churned_customer,

  -- Revenue metrics
  c.monthly_charges AS revenue_at_risk,
  CASE
    WHEN c.churned_customer = 1 THEN c.monthly_charges
    ELSE 0
  END AS churned_revenue,

  -- Placeholder for Python risk score join
  r.risk_level

FROM telco_churn.customers_clean c
LEFT JOIN telco_churn.customers_risk_scored r
ON c.customer_id = r.customer_id;

