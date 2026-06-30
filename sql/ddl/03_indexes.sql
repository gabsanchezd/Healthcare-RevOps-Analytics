-- 03_indexes.sql - INDEXES
CREATE INDEX IF NOT EXISTS idx_dim_patient_bk   ON dim_patient(patient_id);
CREATE INDEX IF NOT EXISTS idx_dim_provider_bk  ON dim_provider(provider_id);
CREATE INDEX IF NOT EXISTS idx_dim_payer_bk     ON dim_payer(payer_id);
CREATE INDEX IF NOT EXISTS idx_dim_facility_bk  ON dim_facility(clinic_id);
CREATE INDEX IF NOT EXISTS idx_dim_collector_bk ON dim_collector(collector_id);
CREATE INDEX IF NOT EXISTS idx_dim_cpt_bk       ON dim_cpt(cpt_code);

CREATE INDEX IF NOT EXISTS idx_fc_patient   ON fact_claims(patient_key);
CREATE INDEX IF NOT EXISTS idx_fc_provider  ON fact_claims(provider_key);
CREATE INDEX IF NOT EXISTS idx_fc_payer     ON fact_claims(payer_key);
CREATE INDEX IF NOT EXISTS idx_fc_facility  ON fact_claims(facility_key);
CREATE INDEX IF NOT EXISTS idx_fc_collector ON fact_claims(collector_key);
CREATE INDEX IF NOT EXISTS idx_fc_cpt       ON fact_claims(cpt_key);
CREATE INDEX IF NOT EXISTS idx_fc_svc_date  ON fact_claims(service_date_key);
CREATE INDEX IF NOT EXISTS idx_fc_claim_id  ON fact_claims(claim_id);

CREATE INDEX IF NOT EXISTS idx_fp_patient  ON fact_payments(patient_key);
CREATE INDEX IF NOT EXISTS idx_fp_payer    ON fact_payments(payer_key);
CREATE INDEX IF NOT EXISTS idx_fp_date     ON fact_payments(payment_date_key);
CREATE INDEX IF NOT EXISTS idx_fp_claim_id ON fact_payments(claim_id);

CREATE INDEX IF NOT EXISTS idx_fa_patient  ON fact_appointments(patient_key);
CREATE INDEX IF NOT EXISTS idx_fa_provider ON fact_appointments(provider_key);
CREATE INDEX IF NOT EXISTS idx_fa_date     ON fact_appointments(appointment_date_key);

CREATE INDEX IF NOT EXISTS idx_fcall_patient ON fact_calls(patient_key);
CREATE INDEX IF NOT EXISTS idx_fcall_date    ON fact_calls(call_date_key);

CREATE INDEX IF NOT EXISTS idx_fm_date    ON fact_marketing(activity_date_key);
CREATE INDEX IF NOT EXISTS idx_fm_channel ON fact_marketing(channel);

CREATE INDEX IF NOT EXISTS idx_fidr_payer    ON fact_idr(payer_key);
CREATE INDEX IF NOT EXISTS idx_fidr_provider ON fact_idr(provider_key);
CREATE INDEX IF NOT EXISTS idx_fidr_claim_id ON fact_idr(claim_id);
CREATE INDEX IF NOT EXISTS idx_fidr_date     ON fact_idr(decision_date_key);

CREATE INDEX IF NOT EXISTS idx_fca_collector ON fact_collector_activity(collector_key);
CREATE INDEX IF NOT EXISTS idx_fca_claim_id  ON fact_collector_activity(claim_id);
CREATE INDEX IF NOT EXISTS idx_fca_date      ON fact_collector_activity(activity_date_key);

CREATE INDEX IF NOT EXISTS idx_fag_snapshot ON fact_claim_aging(snapshot_date_key);
CREATE INDEX IF NOT EXISTS idx_fag_claim_id ON fact_claim_aging(claim_id);
CREATE INDEX IF NOT EXISTS idx_fag_payer    ON fact_claim_aging(payer_key);
CREATE INDEX IF NOT EXISTS idx_fag_collector ON fact_claim_aging(collector_key);