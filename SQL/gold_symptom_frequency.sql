CREATE TABLE gold_symptom_frequency AS

SELECT 'persistent_cough' AS symptom, COUNT(*) AS occurrence
FROM fact_symptoms
WHERE persistent_cough = 1

UNION ALL

SELECT 'chest_pain', COUNT(*)
FROM fact_symptoms
WHERE chest_pain = 1

UNION ALL

SELECT 'shortness_of_breath', COUNT(*)
FROM fact_symptoms
WHERE shortness_of_breath = 1

UNION ALL

SELECT 'fatigue', COUNT(*)
FROM fact_symptoms
WHERE fatigue = 1

UNION ALL

SELECT 'weight_loss', COUNT(*)
FROM fact_symptoms
WHERE weight_loss = 1

UNION ALL

SELECT 'blood_in_cough', COUNT(*)
FROM fact_symptoms
WHERE blood_in_cough = 1

UNION ALL

SELECT 'wheezing', COUNT(*)
FROM fact_symptoms
WHERE wheezing = 1

UNION ALL

SELECT 'loss_of_appetite', COUNT(*)
FROM fact_symptoms
WHERE loss_of_appetite = 1

UNION ALL

SELECT 'voice_change', COUNT(*)
FROM fact_symptoms
WHERE voice_change = 1;