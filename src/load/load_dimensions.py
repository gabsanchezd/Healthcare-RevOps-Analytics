from __future__ import annotations

import argparse
import datetime as dt
import logging
import sqlite3
import sys
from pathlib import Path

import pandas as pd
import yaml

# table -> (surrogate PK column, business-key column)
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


def read_csv(processed_dir: Path, filename: str, usecols: list[str]) -> pd.DataFrame:
    """Read selected columns from a cleaned CSV; return empty frame if absent."""
    path = processed_dir / filename
    if not path.exists():
        logging.warning("Source file missing, skipping: %s", path)
        return pd.DataFrame(columns=usecols)
    return pd.read_csv(path, usecols=lambda c: c in usecols, dtype=str)


def clean_key(series: pd.Series) -> pd.Series:
    """Trim whitespace and drop nulls/blanks from a business-key series."""
    s = series.dropna().astype(str).str.strip()
    return s[(s != "") & (s.str.lower() != "nan")]


def union_keys(processed_dir: Path, sources: list[tuple[str, str]]) -> pd.Series:
    """Union one business key drawn from several (file, column) pairs."""
    parts = []
    for filename, column in sources:
        df = read_csv(processed_dir, filename, [column])
        if column in df.columns:
            parts.append(clean_key(df[column]))
    if not parts:
        return pd.Series(dtype=str)
    return pd.Series(pd.concat(parts, ignore_index=True).unique())


def upsert_dimension(conn: sqlite3.Connection, table: str,
                     frame: pd.DataFrame, attr_cols: list[str]) -> tuple[int, int]:
    pk_col, bk_col = _DIM_KEYS[table]
    loaded_at = dt.datetime.now().isoformat(timespec="seconds")

    existing = {r[0] for r in conn.execute(
        f"SELECT {bk_col} FROM {table} WHERE {pk_col} <> -1")}
    cur_max = conn.execute(f"SELECT MAX({pk_col}) FROM {table}").fetchone()[0]
    next_key = max(cur_max if cur_max is not None else 0, 0) + 1

    inserts, updates = [], []
    for _, row in frame.iterrows():
        bk = row[bk_col]
        attrs = [row.get(c) for c in attr_cols]
        attrs = [None if (pd.isna(a) if not isinstance(a, str) else a == "") else a
                 for a in attrs]
        if bk in existing:
            if attr_cols:
                updates.append((*attrs, loaded_at, bk))
        else:
            inserts.append((next_key, bk, *attrs, loaded_at))
            next_key += 1

    if inserts:
        cols = ", ".join([pk_col, bk_col, *attr_cols, "record_loaded_at"])
        ph = ", ".join("?" for _ in range(len(attr_cols) + 3))
        conn.executemany(f"INSERT INTO {table} ({cols}) VALUES ({ph})", inserts)
    if updates and attr_cols:
        set_clause = ", ".join([f"{c} = ?" for c in attr_cols] + ["record_loaded_at = ?"])
        conn.executemany(
            f"UPDATE {table} SET {set_clause} WHERE {bk_col} = ?", updates)
    conn.commit()
    logging.info("%-15s inserted %5d new, updated %5d existing",
                 table, len(inserts), len(updates))
    return len(inserts), len(updates)


def build_dim_patient(processed_dir: Path) -> tuple[pd.DataFrame, list[str]]:
    keys = union_keys(processed_dir, [
        ("cleaned_appointments.csv", "patient_id"),
        ("cleaned_calls.csv", "patient_id"),
        ("cleaned_claims.csv", "patient_id"),
        ("cleaned_payments.csv", "patient_id"),
        ("cleaned_idr_tracking.csv", "patient_id"),
    ])
    base = pd.DataFrame({"patient_id": keys})
    leads = []
    for f in ("cleaned_appointments.csv", "cleaned_calls.csv"):
        df = read_csv(processed_dir, f, ["patient_id", "lead_source"])
        if {"patient_id", "lead_source"}.issubset(df.columns):
            leads.append(df[["patient_id", "lead_source"]].dropna())
    if leads:
        ls = pd.concat(leads, ignore_index=True)
        ls["patient_id"] = ls["patient_id"].astype(str).str.strip()
        ref = (ls.groupby("patient_id")["lead_source"]
                 .agg(lambda s: s.mode().iat[0] if not s.mode().empty else None)
                 .rename("referral_source").reset_index())
        base = base.merge(ref, on="patient_id", how="left")
    else:
        base["referral_source"] = None
    return base, ["referral_source"]


def build_dim_provider(processed_dir: Path) -> tuple[pd.DataFrame, list[str]]:
    keys = union_keys(processed_dir, [
        ("cleaned_claims.csv", "provider_id"),
        ("cleaned_appointments.csv", "provider_id"),
        ("cleaned_idr_tracking.csv", "provider_id"),
        ("cleaned_claim_aging.csv", "provider_id"),
    ])
    return pd.DataFrame({"provider_id": keys}), []


def build_dim_payer(processed_dir: Path) -> tuple[pd.DataFrame, list[str]]:
    keys = union_keys(processed_dir, [
        ("cleaned_claims.csv", "payer_id"),
        ("cleaned_payments.csv", "payer_id"),
        ("cleaned_idr_tracking.csv", "payer_id"),
        ("cleaned_claim_aging.csv", "payer_id"),
    ])
    base = pd.DataFrame({"payer_id": keys})
    claims = read_csv(processed_dir, "cleaned_claims.csv",
                      ["payer_id", "payer_name_standardized"])
    if {"payer_id", "payer_name_standardized"}.issubset(claims.columns):
        claims["payer_id"] = claims["payer_id"].astype(str).str.strip()
        names = (claims.dropna(subset=["payer_id"])
                       .groupby("payer_id")["payer_name_standardized"]
                       .agg(lambda s: s.mode().iat[0] if not s.mode().empty else None)
                       .rename("payer_name").reset_index())
        base = base.merge(names, on="payer_id", how="left")
    else:
        base["payer_name"] = None
    base["payer_name"] = base["payer_name"].fillna(base["payer_id"])
    return base, ["payer_name"]


def build_dim_facility(processed_dir: Path) -> tuple[pd.DataFrame, list[str]]:
    keys = union_keys(processed_dir, [
        ("cleaned_appointments.csv", "clinic_id"),
        ("cleaned_claims.csv", "clinic_id"),
        ("cleaned_claim_aging.csv", "clinic_id"),
    ])
    return pd.DataFrame({"clinic_id": keys}), []


def build_dim_collector(processed_dir: Path) -> tuple[pd.DataFrame, list[str]]:
    keys = union_keys(processed_dir, [
        ("cleaned_collector_workqueue.csv", "collector_id"),
        ("cleaned_claims.csv", "collector_id"),
        ("cleaned_idr_tracking.csv", "collector_id"),
        ("cleaned_claim_aging.csv", "collector_id"),
    ])
    base = pd.DataFrame({"collector_id": keys})
    wq = read_csv(processed_dir, "cleaned_collector_workqueue.csv",
                  ["collector_id", "activity_date", "collector_status"])
    if {"collector_id", "collector_status"}.issubset(wq.columns):
        wq = wq.dropna(subset=["collector_id"]).copy()
        wq["collector_id"] = wq["collector_id"].astype(str).str.strip()
        if "activity_date" in wq.columns:
            wq["activity_date"] = pd.to_datetime(wq["activity_date"], errors="coerce")
            wq = wq.sort_values("activity_date")
        latest = (wq.groupby("collector_id")["collector_status"]
                    .last().rename("collector_status").reset_index())
        base = base.merge(latest, on="collector_id", how="left")
    else:
        base["collector_status"] = None
    return base, ["collector_status"]


def build_dim_cpt(processed_dir: Path) -> tuple[pd.DataFrame, list[str]]:
    keys = union_keys(processed_dir, [
        ("cleaned_claims.csv", "cpt_code"),
        ("cleaned_idr_tracking.csv", "cpt_code"),
    ])
    return pd.DataFrame({"cpt_code": keys}), []


_BUILDERS = {
    "dim_patient":  build_dim_patient,
    "dim_provider": build_dim_provider,
    "dim_payer":    build_dim_payer,
    "dim_facility": build_dim_facility,
    "dim_collector":build_dim_collector,
    "dim_cpt":      build_dim_cpt,
}


def main(argv: list[str] | None = None) -> int:
    parser = argparse.ArgumentParser(description="Load RCM warehouse dimensions.")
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

    logging.info("=== Phase 4.1 dimension load started ===")
    conn = sqlite3.connect(db_path)
    conn.execute("PRAGMA foreign_keys = ON;")
    try:
        for table, builder in _BUILDERS.items():
            frame, attr_cols = builder(processed_dir)
            upsert_dimension(conn, table, frame, attr_cols)
    finally:
        conn.close()
    logging.info("=== Dimension load complete ===")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())