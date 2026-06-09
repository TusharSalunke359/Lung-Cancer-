SELECT
    p.city,
    d.cancer_stage,
    COUNT(*) AS patients
FROM fact_diagnosis d
JOIN dim_patient p
ON d.patient_id = p.patient_id
GROUP BY p.city, d.cancer_stage;