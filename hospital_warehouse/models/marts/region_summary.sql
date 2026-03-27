SELECT
    parent_org,
    COUNT(*)                    AS hospital_count,
    SUM(total_attendances)      AS total_attendances,
    SUM(over_4hrs_type1)        AS total_over_4hrs,
    SUM(wait_12plus_hrs)        AS total_12plus_waits,
    SUM(emergency_admissions)   AS total_emergencies,
    ROUND(SUM(over_4hrs_type1)::numeric / NULLIF(SUM(attendances_type1), 0) * 100, 2) AS pct_over_4hrs
FROM {{ ref('stg_hospitals') }}
GROUP BY parent_org
ORDER BY total_12plus_waits DESC