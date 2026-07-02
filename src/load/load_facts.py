"""load_facts.py - Phase 4.2: load the eight fact tables (key resolution + -1 routing + date parsing + derived flags)."""
from __future__ import annotations

import argparse
import datetime as dt
import logging
import sqlite3
import sys
from pathlib import Path

import pandas as pd
import yaml

_DIM_KEYS = {
    "dim_patient":  ("patient_key", "patient_id"),
    "dim_provider": ("provider_key", "provider_id"),
    "dim_payer":    ("payer_key", "payer_id"),
    "dim_facility": ("facility_key", "clinic_id"),
    "dim_collector":("collector_key", "collector_id"),
    "dim_cpt":      ("cpt_key", "cpt_code"),
}


def configure_logging(level: str, log_file: Path | None) -> None:
    handlers: list[logging.Handler] = [logging.StreamHandler(sys.stdout)]
    if log_file is not None:
        log_file.parent.mkdir(parents=True, exist_ok=True)
        handlers.append(logging.FileHandler(log_file, encoding="utf-8"))
    logging.basicConfig(
        level=getattr(logging, level.upper(), logging.INFO),
        format="%(asctime)s | %(levelname)-7s | %(message)s",
        handlers=handlers,
    )


def read_csv(processed_dir: Path, filename: str) -> pd.DataFrame:
    path = processed_dir / filename
    if not path.exists():
        logging.warning("Source file missing, skipping: %s", path)
        return pd.DataFrame()
    return pd.read_csv(path, dtype=str)


def col(df: pd.DataFrame, name: str) -> pd.Series:
    """Return df[name], or an all-empty Series aligned to df if absent."""
    if name in df.columns:
        return df[name]
    return pd.Series([None] * len(df), index=df.index, dtype="object")


def load_key_maps(conn: sqlite3.Connection) -> dict[str, dict[str, int]]:
    maps: dict[str, dict[str, int]] = {}
    for table, (sk, bk) in _DIM_KEYS.items():
        maps[table] = {str(r[0]): int(r[1]) for r in
                       conn.execute(f"SELECT {bk}, {sk} FROM {table} WHERE {sk} <> -1")}
    return maps


def resolve_key(series: pd.Series, key_map: dict[str, int]) -> pd.Series:
    cleaned = series.fillna("").astype(str).str.strip()
    return cleaned.map(lambda v: key_map.get(v, -1)).astype(int)


def to_date_key(series: pd.Series) -> pd.Series:
    parsed = pd.to_datetime(series, errors="coerce")
    keys = parsed.dt.strftime("%Y%m%d")
    return keys.fillna("-1").astype(int)


def flag(series: pd.Series, predicate) -> pd.Series:
    return series.fillna("").astype(str).str.strip().map(
        lambda v: 1 if predicate(v) else 0).astype(int)


def num(series: pd.Series) -> pd.Series:
    return pd.to_numeric(series, errors="coerce")


def write_fact(conn: sqlite3.Connection, table: str, frame: pd.DataFrame) -> int:
    loaded_at = dt.datetime.now().isoformat(timespec="seconds")
    frame = frame.copy()
    frame["record_loaded_at"] = loaded_at
    conn.execute(f"DELETE FROM {table}")
    frame = frame.astype(object).where(pd.notna(frame), None)
    cols = list(frame.columns)
    ph = ", ".join("?" for _ in cols)
    conn.executemany(
        f"INSERT INTO {table} ({', '.join(cols)}) VALUES ({ph})",
        frame.itertuples(index=False, name=None),
    )
    conn.commit()
    n = conn.execute(f"SELECT COUNT(*) FROM {table}").fetchone()[0]
    logging.info("%-24s loaded %7d rows", table, n)
    return n


def load_fact_claims(conn, processed_dir, km):
    df = read_csv(processed_dir, "cleaned_claims.csv")
    if df.empty:
        return
    out = pd.DataFrame({
        "claim_id": col(df, "claim_id"),
        "appointment_id": col(df, "appointment_id"),
        "patient_key": resolve_key(col(df, "patient_id"), km["dim_patient"]),
        "provider_key": resolve_key(col(df, "provider_id"), km["dim_provider"]),
        "payer_key": resolve_key(col(df, "payer_id"), km["dim_payer"]),
        "facility_key": resolve_key(col(df, "clinic_id"), km["dim_facility"]),
        "collector_key": resolve_key(col(df, "collector_id"), km["dim_collector"]),
        "cpt_key": resolve_key(col(df, "cpt_code"), km["dim_cpt"]),
        "service_date_key": to_date_key(col(df, "dos")),
        "submission_date_key": to_date_key(col(df, "submission_date")),
        "charge_amount": num(col(df, "charge_amount")),
        "allowed_amount": num(col(df, "allowed_amount")),
        "days_to_submit": num(col(df, "days_to_submit")),
        "claim_status": col(df, "claim_status"),
        "denial_reason": col(df, "denial_reason"),
        "denial_flag": flag(col(df, "claim_status"), lambda v: v.lower() == "denied"),
        "auth_required_flag": flag(col(df, "auth_required_flag"),
                                   lambda v: v.lower() in ("1", "true", "yes", "y")),
        "auth_on_file_flag": flag(col(df, "auth_on_file_flag"),
                                  lambda v: v.lower() in ("1", "true", "yes", "y")),
    })
    write_fact(conn, "fact_claims", out)


def load_fact_payments(conn, processed_dir, km):
    df = read_csv(processed_dir, "cleaned_payments.csv")
    if df.empty:
        return
    out = pd.DataFrame({
        "payment_id": col(df, "payment_id"),
        "claim_id": col(df, "claim_id"),
        "patient_key": resolve_key(col(df, "patient_id"), km["dim_patient"]),
        "payer_key": resolve_key(col(df, "payer_id"), km["dim_payer"]),
        "payment_date_key": to_date_key(col(df, "payment_date")),
        "deposit_date_key": to_date_key(col(df, "deposit_date")),
        "insurance_payment": num(col(df, "insurance_payment")),
        "patient_payment": num(col(df, "patient_payment")),
        "total_payment": num(col(df, "total_payment")),
        "adjustment_amount": num(col(df, "adjustment_amount")),
        "writeoff_amount": num(col(df, "writeoff_amount")),
        "payment_method": col(df, "payment_method"),
        "posting_status": col(df, "posting_status"),
        "is_reversal": flag(col(df, "is_reversal"),
                            lambda v: v.lower() in ("1", "true", "yes", "y")),
        "is_orphan_payment": flag(col(df, "is_orphan_payment"),
                                  lambda v: v.lower() in ("1", "true", "yes", "y")),
    })
    write_fact(conn, "fact_payments", out)


def load_fact_appointments(conn, processed_dir, km):
    df = read_csv(processed_dir, "cleaned_appointments.csv")
    if df.empty:
        return
    out = pd.DataFrame({
        "appointment_id": col(df, "appointment_id"),
        "patient_key": resolve_key(col(df, "patient_id"), km["dim_patient"]),
        "provider_key": resolve_key(col(df, "provider_id"), km["dim_provider"]),
        "facility_key": resolve_key(col(df, "clinic_id"), km["dim_facility"]),
        "appointment_date_key": to_date_key(col(df, "appointment_date")),
        "scheduled_date_key": to_date_key(col(df, "scheduled_date")),
        "appointment_status": col(df, "appointment_status"),
        "no_show_flag": flag(col(df, "appointment_status"),
                             lambda v: v.lower().replace(" ", "") in ("noshow", "no-show")),
        "visit_type": col(df, "visit_type"),
        "lead_source": col(df, "lead_source"),
    })
    write_fact(conn, "fact_appointments", out)


def load_fact_calls(conn, processed_dir, km):
    df = read_csv(processed_dir, "cleaned_calls.csv")
    if df.empty:
        return
    out = pd.DataFrame({
        "call_id": col(df, "call_id"),
        "patient_key": resolve_key(col(df, "patient_id"), km["dim_patient"]),
        "call_date_key": to_date_key(col(df, "call_date")),
        "duration_seconds": num(col(df, "duration_seconds")),
        "answered_flag": flag(col(df, "answered_flag"),
                              lambda v: v.lower() in ("1", "true", "yes", "y")),
        "missed_flag": flag(col(df, "missed_flag"),
                            lambda v: v.lower() in ("1", "true", "yes", "y")),
        "booked_appointment_flag": flag(col(df, "booked_appointment_flag"),
                                        lambda v: v.lower() in ("1", "true", "yes", "y")),
        "agent_name": col(df, "agent_name"),
        "lead_source": col(df, "lead_source"),
    })
    write_fact(conn, "fact_calls", out)


def load_fact_marketing(conn, processed_dir, km):
    df = read_csv(processed_dir, "cleaned_marketing.csv")
    if df.empty:
        return
    out = pd.DataFrame({
        "activity_date_key": to_date_key(col(df, "date")),
        "channel": col(df, "platform"),
        "campaign_name": col(df, "campaign_name"),
        "spend": num(col(df, "spend")),
        "impressions": num(col(df, "impressions")),
        "clicks": num(col(df, "clicks")),
        "leads": num(col(df, "leads")),
    })
    write_fact(conn, "fact_marketing", out)


def load_fact_idr(conn, processed_dir, km):
    df = read_csv(processed_dir, "cleaned_idr_tracking.csv")
    if df.empty:
        return
    out = pd.DataFrame({
        "idr_id": col(df, "idr_id"),
        "claim_id": col(df, "claim_id"),
        "patient_key": resolve_key(col(df, "patient_id"), km["dim_patient"]),
        "provider_key": resolve_key(col(df, "provider_id"), km["dim_provider"]),
        "payer_key": resolve_key(col(df, "payer_id"), km["dim_payer"]),
        "collector_key": resolve_key(col(df, "collector_id"), km["dim_collector"]),
        "cpt_key": resolve_key(col(df, "cpt_code"), km["dim_cpt"]),
        "submission_date_key": to_date_key(col(df, "date_submitted")),
        "decision_date_key": to_date_key(col(df, "determination_date")),
        "additional_owed": num(col(df, "additional_owed")),
        "additional_collected": num(col(df, "additional_collected")),
        "outstanding_balance": num(col(df, "outstanding_balance")),
        "insurance_offer_amount": num(col(df, "insurance_offer_amount")),
        "idr_offer_amount": num(col(df, "idr_offer_amount")),
        "calculated_outstanding_balance": num(col(df, "calculated_outstanding_balance")),
        "determination_days": num(col(df, "determination_days")),
        "idr_status": col(df, "idr_status"),
        "idr_type": col(df, "idr_type"),
        "win_flag": flag(col(df, "idr_status"), lambda v: v.lower() == "idr won"),
    })
    write_fact(conn, "fact_idr", out)


def load_fact_collector_activity(conn, processed_dir, km):
    df = read_csv(processed_dir, "cleaned_collector_workqueue.csv")
    if df.empty:
        return
    out = pd.DataFrame({
        "activity_id": col(df, "activity_id"),
        "claim_id": col(df, "claim_id"),
        "collector_key": resolve_key(col(df, "collector_id"), km["dim_collector"]),
        "activity_date_key": to_date_key(col(df, "activity_date")),
        "activity_type": col(df, "activity_type"),
        "touches": num(col(df, "touches")),
    })
    write_fact(conn, "fact_collector_activity", out)


def load_fact_claim_aging(conn, processed_dir, km):
    df = read_csv(processed_dir, "cleaned_claim_aging.csv")
    if df.empty:
        return
    out = pd.DataFrame({
        "snapshot_date_key": to_date_key(col(df, "snapshot_date")),
        "claim_id": col(df, "claim_id"),
        "collector_key": resolve_key(col(df, "collector_id"), km["dim_collector"]),
        "payer_key": resolve_key(col(df, "payer_id"), km["dim_payer"]),
        "provider_key": resolve_key(col(df, "provider_id"), km["dim_provider"]),
        "facility_key": resolve_key(col(df, "clinic_id"), km["dim_facility"]),
        "days_outstanding": num(col(df, "days_outstanding")),
        "aging_bucket": col(df, "aging_bucket"),
        "current_balance": num(col(df, "current_balance")),
    })
    write_fact(conn, "fact_claim_aging", out)


_LOADERS = [
    load_fact_claims,
    load_fact_payments,
    load_fact_appointments,
    load_fact_calls,
    load_fact_marketing,
    load_fact_idr,
    load_fact_collector_activity,
    load_fact_claim_aging,
]


def main(argv: list[str] | None = None) -> int:
    parser = argparse.ArgumentParser(description="Load RCM warehouse facts.")
    parser.add_argument("--config", default="config/warehouse.yml", type=Path)
    args = parser.parse_args(argv)

    cfg = yaml.safe_load(args.config.read_text(encoding="utf-8"))
    log_cfg = cfg.get("logging", {})
    configure_logging(log_cfg.get("level", "INFO"),
                      Path(log_cfg["file"]) if log_cfg.get("file") else None)

    processed_dir = Path(cfg["paths"]["processed_dir"])
    db_path = Path(cfg["paths"]["database"])
    if not db_path.exists():
        raise FileNotFoundError(
            f"Warehouse DB not found at {db_path}. Run build_warehouse.py first.")

    logging.info("=== Phase 4.2 fact load started ===")
    conn = sqlite3.connect(db_path)
    conn.execute("PRAGMA foreign_keys = ON;")
    try:
        key_maps = load_key_maps(conn)
        for loader in _LOADERS:
            loader(conn, processed_dir, key_maps)
    finally:
        conn.close()
    logging.info("=== Fact load complete ===")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())