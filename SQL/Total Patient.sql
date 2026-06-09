CREATE TABLE gold_total_patients AS
SELECT
    COUNT(DISTINCT patient_id) AS total_patients
FROM dim_patient
WHERE is_current = 1;

SELECT * FROM gold_total_patients;