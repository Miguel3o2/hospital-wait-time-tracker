SELECT
    org_name,
    org_code,
    parent_org,
    total_attendances,
    over_4hrs_type1,
    wait_12plus_hrs,
    emergency_admissions,
    CASE
        WHEN total_attendances = 0 THEN 0
        ELSE ROUND((over_4hrs_type1::numeric / NULLIF(attendances_type1, 0)) * 100, 2)
    END AS pct_waiting_over_4hrs,
    CASE
        WHEN wait_12plus_hrs > 100 THEN 'CRITICAL'
        WHEN wait_12plus_hrs > 20  THEN 'WARNING'
        ELSE 'OK'
    END AS wait_status
FROM {{ ref('stg_hospitals') }}
ORDER BY wait_12plus_hrs DESC