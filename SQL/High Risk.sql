CREATE TABLE gold_high_risk_patients AS

SELECT
    COUNT(*) AS high_risk_patients
FROM fact_symptoms
WHERE persistent_cough = 1
OR chest_pain = 1
OR weight_loss = 1
OR blood_in_cough = 1;

SELECT * FROM gold_high_risk_patients;