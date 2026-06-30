-- 02_facts.sql - FACT tables
PRAGMA foreign_keys = ON;

CREATE TABLE IF NOT EXISTS fact_claims (
    claim_key            INTEGER PRIMARY KEY,
    claim_id             TEXT NOT NULL,
    appointment_id       TEXT,
    patient_key          INTEGER NOT NULL DEFAULT -1,
    provider_key         INTEGER NOT NULL DEFAULT -1,
    payer_key            INTEGER NOT NULL DEFAULT -1,
    facility_key         INTEGER NOT NULL DEFAULT -1,
    collector_key        INTEGER NOT NULL DEFAULT -1,
    cpt_key              INTEGER NOT NULL DEFAULT -1,
    service_date_key     INTEGER NOT NULL DEFAULT -1,
    submission_date_key  INTEGER NOT NULL DEFAULT -1,
    charge_amount        REAL,
    allowed_amount       REAL,
    days_to_submit       INTEGER,
    claim_status         TEXT,
    denial_reason        TEXT,
    denial_flag          INTEGER DEFAULT 0,
    auth_required_flag   INTEGER DEFAULT 0,
    auth_on_file_flag    INTEGER DEFAULT 0,
    record_loaded_at     TEXT,
    FOREIGN KEY (patient_key)         REFERENCES dim_patient(patient_key),
    FOREIGN KEY (provider_key)        REFERENCES dim_provider(provider_key),
    FOREIGN KEY (payer_key)           REFERENCES dim_payer(payer_key),
    FOREIGN KEY (facility_key)        REFERENCES dim_facility(facility_key),
    FOREIGN KEY (collector_key)       REFERENCES dim_collector(collector_key),
    FOREIGN KEY (cpt_key)             REFERENCES dim_cpt(cpt_key),
    FOREIGN KEY (service_date_key)    REFERENCES dim_calendar(date_key),
    FOREIGN KEY (submission_date_key) REFERENCES dim_calendar(date_key)
);

CREATE TABLE IF NOT EXISTS fact_payments (
    payment_key          INTEGER PRIMARY KEY,
    payment_id           TEXT,
    claim_id             TEXT,
    patient_key          INTEGER NOT NULL DEFAULT -1,
    payer_key            INTEGER NOT NULL DEFAULT -1,
    payment_date_key     INTEGER NOT NULL DEFAULT -1,
    deposit_date_key     INTEGER NOT NULL DEFAULT -1,
    insurance_payment    REAL,
    patient_payment      REAL,
    total_payment        REAL,
    adjustment_amount    REAL,
    writeoff_amount      REAL,
    payment_method       TEXT,
    posting_status       TEXT,
    is_reversal          INTEGER DEFAULT 0,
    is_orphan_payment    INTEGER DEFAULT 0,
    record_loaded_at     TEXT,
    FOREIGN KEY (patient_key)      REFERENCES dim_patient(patient_key),
    FOREIGN KEY (payer_key)        REFERENCES dim_payer(payer_key),
    FOREIGN KEY (payment_date_key) REFERENCES dim_calendar(date_key),
    FOREIGN KEY (deposit_date_key) REFERENCES dim_calendar(date_key)
);

CREATE TABLE IF NOT EXISTS fact_appointments (
    appointment_key      INTEGER PRIMARY KEY,
    appointment_id       TEXT,
    patient_key          INTEGER NOT NULL DEFAULT -1,
    provider_key         INTEGER NOT NULL DEFAULT -1,
    facility_key         INTEGER NOT NULL DEFAULT -1,
    appointment_date_key INTEGER NOT NULL DEFAULT -1,
    scheduled_date_key   INTEGER NOT NULL DEFAULT -1,
    appointment_status   TEXT,
    no_show_flag         INTEGER DEFAULT 0,
    visit_type           TEXT,
    lead_source          TEXT,
    record_loaded_at     TEXT,
    FOREIGN KEY (patient_key)          REFERENCES dim_patient(patient_key),
    FOREIGN KEY (provider_key)         REFERENCES dim_provider(provider_key),
    FOREIGN KEY (facility_key)         REFERENCES dim_facility(facility_key),
    FOREIGN KEY (appointment_date_key) REFERENCES dim_calendar(date_key),
    FOREIGN KEY (scheduled_date_key)   REFERENCES dim_calendar(date_key)
);

CREATE TABLE IF NOT EXISTS fact_calls (
    call_key                INTEGER PRIMARY KEY,
    call_id                 TEXT,
    patient_key             INTEGER NOT NULL DEFAULT -1,
    call_date_key           INTEGER NOT NULL DEFAULT -1,
    duration_seconds        INTEGER,
    answered_flag           INTEGER DEFAULT 0,
    missed_flag             INTEGER DEFAULT 0,
    booked_appointment_flag INTEGER DEFAULT 0,
    agent_name              TEXT,
    lead_source             TEXT,
    record_loaded_at        TEXT,
    FOREIGN KEY (patient_key)   REFERENCES dim_patient(patient_key),
    FOREIGN KEY (call_date_key) REFERENCES dim_calendar(date_key)
);

CREATE TABLE IF NOT EXISTS fact_marketing (
    marketing_key        INTEGER PRIMARY KEY,
    activity_date_key    INTEGER NOT NULL DEFAULT -1,
    channel              TEXT,
    campaign_name        TEXT,
    spend                REAL,
    impressions          INTEGER,
    clicks               INTEGER,
    leads                INTEGER,
    record_loaded_at     TEXT,
    FOREIGN KEY (activity_date_key) REFERENCES dim_calendar(date_key)
);

CREATE TABLE IF NOT EXISTS fact_idr (
    idr_key                       INTEGER PRIMARY KEY,
    idr_id                        TEXT,
    claim_id                      TEXT,
    patient_key                   INTEGER NOT NULL DEFAULT -1,
    provider_key                  INTEGER NOT NULL DEFAULT -1,
    payer_key                     INTEGER NOT NULL DEFAULT -1,
    collector_key                 INTEGER NOT NULL DEFAULT -1,
    cpt_key                       INTEGER NOT NULL DEFAULT -1,
    submission_date_key           INTEGER NOT NULL DEFAULT -1,
    decision_date_key             INTEGER NOT NULL DEFAULT -1,
    additional_owed               REAL,
    additional_collected          REAL,
    outstanding_balance           REAL,
    insurance_offer_amount        REAL,
    idr_offer_amount              REAL,
    calculated_outstanding_balance REAL,
    determination_days            INTEGER,
    idr_status                    TEXT,
    idr_type                      TEXT,
    win_flag                      INTEGER DEFAULT 0,
    record_loaded_at              TEXT,
    FOREIGN KEY (patient_key)        REFERENCES dim_patient(patient_key),
    FOREIGN KEY (provider_key)       REFERENCES dim_provider(provider_key),
    FOREIGN KEY (payer_key)          REFERENCES dim_payer(payer_key),
    FOREIGN KEY (collector_key)      REFERENCES dim_collector(collector_key),
    FOREIGN KEY (cpt_key)            REFERENCES dim_cpt(cpt_key),
    FOREIGN KEY (submission_date_key) REFERENCES dim_calendar(date_key),
    FOREIGN KEY (decision_date_key)  REFERENCES dim_calendar(date_key)
);

CREATE TABLE IF NOT EXISTS fact_collector_activity (
    activity_key         INTEGER PRIMARY KEY,
    activity_id          TEXT,
    claim_id             TEXT,
    collector_key        INTEGER NOT NULL DEFAULT -1,
    activity_date_key    INTEGER NOT NULL DEFAULT -1,
    activity_type        TEXT,
    touches              INTEGER,
    record_loaded_at     TEXT,
    FOREIGN KEY (collector_key)     REFERENCES dim_collector(collector_key),
    FOREIGN KEY (activity_date_key) REFERENCES dim_calendar(date_key)
);

CREATE TABLE IF NOT EXISTS fact_claim_aging (
    aging_key            INTEGER PRIMARY KEY,
    snapshot_date_key    INTEGER NOT NULL DEFAULT -1,
    claim_id             TEXT NOT NULL,
    collector_key        INTEGER NOT NULL DEFAULT -1,
    payer_key            INTEGER NOT NULL DEFAULT -1,
    provider_key         INTEGER NOT NULL DEFAULT -1,
    facility_key         INTEGER NOT NULL DEFAULT -1,
    days_outstanding     INTEGER,
    aging_bucket         TEXT,
    current_balance      REAL,
    record_loaded_at     TEXT,
    FOREIGN KEY (snapshot_date_key) REFERENCES dim_calendar(date_key),
    FOREIGN KEY (collector_key)     REFERENCES dim_collector(collector_key),
    FOREIGN KEY (payer_key)         REFERENCES dim_payer(payer_key),
    FOREIGN KEY (provider_key)      REFERENCES dim_provider(provider_key),
    FOREIGN KEY (facility_key)      REFERENCES dim_facility(facility_key)
);