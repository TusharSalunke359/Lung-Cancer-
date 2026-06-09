CREATE TABLE gold_cancer_stage_distribution AS
SELECT
    cancer_stage,
    COUNT(*) AS total_patients
FROM fact_diagnosis
GROUP BY cancer_stage
ORDER BY total_patients DESC;