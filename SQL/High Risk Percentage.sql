CREATE TABLE gold_risk_percentage AS

SELECT
    ROUND(
        (COUNT(*) * 100.0) /
        (SELECT COUNT(*) FROM dim_patient WHERE is_current = 1),
        2
    ) AS risk_percentage
FROM fact_symptoms
WHERE persistent_cough = 1
OR chest_pain = 1
OR weight_loss = 1
OR blood_in_cough = 1;

SELECT * FROM gold_risk_percentage;