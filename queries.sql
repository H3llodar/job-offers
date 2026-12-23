SELECT location, COUNT(*) AS offers
FROM job_offers
GROUP BY location
ORDER BY offers DESC;

SELECT title, salary_pln
FROM job_offers
WHERE salary_pln IS NOT NULL
ORDER BY salary_pln DESC;

-- This is a simple text search, not a proper skills table yet.
SELECT COUNT(*) AS offers_with_sql
FROM job_offers
WHERE skills LIKE '%SQL%';
