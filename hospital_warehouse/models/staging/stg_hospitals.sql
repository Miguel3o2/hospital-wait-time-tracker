SELECT
    org_code,
    org_name,
    parent_org,
    period,
    attendances_type1,
    attendances_type2,
    attendances_other,
    attendances_type1 + attendances_type2 + attendances_other AS total_attendances,
    over_4hrs_type1,
    over_4hrs_type2,
    over_4hrs_other,
    wait_4_12hrs,
    wait_12plus_hrs,
    emergency_admissions
FROM public.hospital_attendances
WHERE org_code IS NOT NULL