CREATE TABLE gold_smoking_vs_cancer AS
SELECT
    lr.smoking_status,
    d.cancer_stage,
    COUNT(*) AS total_patients
FROM fact_lifestyle_risk lr
JOIN fact_diagnosis d
ON lr.patient_id = d.patient_id
GROUP BY lr.smoking_status, d.cancer_stage
ORDER BY total_patients DESC;