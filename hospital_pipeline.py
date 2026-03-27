import pandas as pd
import psycopg2

FILE = "March-2024-revised-130624-abcdef123.csv"
DB = {
    "host": "localhost",
    "dbname": "postgres",
    "user": "postgres",
    "password": "5157776",
    "port": 5432
}

# ── EXTRACT ──────────────────────────────────────────
def extract(filepath):
    df = pd.read_csv(filepath)
    print(f"Extracted {len(df)} rows")
    return df

# ── TRANSFORM ────────────────────────────────────────
def transform(df):
    # rename columns to clean names
    df = df.rename(columns={
        "Period":                                          "period",
        "Org Code":                                        "org_code",
        "Parent Org":                                      "parent_org",
        "Org name":                                        "org_name",
        "A&E attendances Type 1":                          "attendances_type1",
        "A&E attendances Type 2":                          "attendances_type2",
        "A&E attendances Other A&E Department":            "attendances_other",
        "Attendances over 4hrs Type 1":                    "over_4hrs_type1",
        "Attendances over 4hrs Type 2":                    "over_4hrs_type2",
        "Attendances over 4hrs Other Department":          "over_4hrs_other",
        "Patients who have waited 4-12 hs from DTA to admission":  "wait_4_12hrs",
        "Patients who have waited 12+ hrs from DTA to admission":  "wait_12plus_hrs",
        "Emergency admissions via A&E - Type 1":           "emergency_admissions"
    })

    # keep only columns we need
    cols = ["period", "org_code", "parent_org", "org_name",
            "attendances_type1", "attendances_type2", "attendances_other",
            "over_4hrs_type1", "over_4hrs_type2", "over_4hrs_other",
            "wait_4_12hrs", "wait_12plus_hrs", "emergency_admissions"]
    df = df[cols]
    return df

# ── LOAD ──────────────────────────────────────────────
def load(df):
    conn = psycopg2.connect(**DB)
    cur = conn.cursor()
    for _, row in df.iterrows():
        cur.execute("""
            INSERT INTO hospital_attendances (period, org_code, parent_org, org_name,
            attendances_type1, attendances_type2, attendances_other,
            over_4hrs_type1, over_4hrs_type2, over_4hrs_other,
            wait_4_12hrs, wait_12plus_hrs, emergency_admissions)
            VALUES (%s, %s, %s, %s, %s, %s, %s, %s, %s, %s, %s, %s, %s)
        """, tuple(row))
    conn.commit()
    cur.close()
    conn.close()
    print(f"Loaded {len(df)} rows into database")

# ── RUN ───────────────────────────────────────────────
df = extract(FILE)
df = transform(df)
load(df)
print("Pipeline complete.")