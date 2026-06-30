-- 01_dimensions.sql - DIMENSION tables
PRAGMA foreign_keys = ON;

CREATE TABLE IF NOT EXISTS dim_patient (
    patient_key        INTEGER PRIMARY KEY,
    patient_id         TEXT NOT NULL,
    referral_source    TEXT,
    age_band           TEXT,
    gender             TEXT,
    zip3               TEXT,
    state              TEXT,
    source_system      TEXT DEFAULT 'extracted',
    record_loaded_at   TEXT
);

CREATE TABLE IF NOT EXISTS dim_provider (
    provider_key       INTEGER PRIMARY KEY,
    provider_id        TEXT NOT NULL,
    provider_name      TEXT,
    specialty          TEXT,
    npi                TEXT,
    source_system      TEXT DEFAULT 'extracted',
    record_loaded_at   TEXT
);

CREATE TABLE IF NOT EXISTS dim_payer (
    payer_key          INTEGER PRIMARY KEY,
    payer_id           TEXT,
    payer_name         TEXT NOT NULL,
    payer_type         TEXT,
    is_government      INTEGER DEFAULT 0,
    source_system      TEXT DEFAULT 'extracted',
    record_loaded_at   TEXT
);

CREATE TABLE IF NOT EXISTS dim_facility (
    facility_key       INTEGER PRIMARY KEY,
    clinic_id          TEXT NOT NULL,
    facility_name      TEXT,
    region             TEXT,
    state              TEXT,
    source_system      TEXT DEFAULT 'extracted',
    record_loaded_at   TEXT
);

CREATE TABLE IF NOT EXISTS dim_collector (
    collector_key      INTEGER PRIMARY KEY,
    collector_id       TEXT NOT NULL,
    collector_name     TEXT,
    team               TEXT,
    collector_status   TEXT,
    source_system      TEXT DEFAULT 'extracted',
    record_loaded_at   TEXT
);

CREATE TABLE IF NOT EXISTS dim_cpt (
    cpt_key            INTEGER PRIMARY KEY,
    cpt_code           TEXT NOT NULL,
    cpt_description    TEXT,
    cpt_category       TEXT,
    source_system      TEXT DEFAULT 'extracted',
    record_loaded_at   TEXT
);

CREATE TABLE IF NOT EXISTS dim_calendar (
    date_key           INTEGER PRIMARY KEY,
    full_date          TEXT,
    year               INTEGER,
    quarter            INTEGER,
    month              INTEGER,
    month_name         TEXT,
    day                INTEGER,
    day_of_week        INTEGER,
    day_name           TEXT,
    week_of_year       INTEGER,
    is_weekend         INTEGER,
    is_month_end       INTEGER,
    fiscal_year        INTEGER,
    fiscal_quarter     INTEGER
);