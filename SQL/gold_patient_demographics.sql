CREATE TABLE gold_patient_demographics AS

SELECT
    city,
    gender,
    COUNT(*) AS total_patients
FROM dim_patient
WHERE is_current = 1
GROUP BY city, gender
ORDER BY total_patients DESC;