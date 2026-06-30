from __future__ import annotations

import argparse
import datetime as dt
import logging
import sqlite3
import sys
from pathlib import Path

import yaml

_DIMENSIONS_NEEDING_UNKNOWN = {
    "dim_patient":  {"patient_id": "UNKNOWN"},
    "dim_provider": {"provider_id": "UNKNOWN", "provider_name": "Unknown Provider"},
    "dim_payer":    {"payer_name": "Unknown Payer", "payer_type": "Unknown"},
    "dim_facility": {"clinic_id": "UNKNOWN", "facility_name": "Unknown Facility"},
    "dim_collector":{"collector_id": "UNKNOWN", "collector_name": "Unknown Collector"},
    "dim_cpt":      {"cpt_code": "UNKNOWN", "cpt_description": "Unknown Procedure"},
}

_DIM_KEY_COLUMN = {
    "dim_patient": "patient_key",
    "dim_provider": "provider_key",
    "dim_payer": "payer_key",
    "dim_facility": "facility_key",
    "dim_collector": "collector_key",
    "dim_cpt": "cpt_key",
}


def load_config(config_path: Path) -> dict:
    with config_path.open("r", encoding="utf-8") as fh:
        return yaml.safe_load(fh)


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


def connect(db_path: Path, rebuild: bool) -> sqlite3.Connection:
    db_path.parent.mkdir(parents=True, exist_ok=True)
    if rebuild and db_path.exists():
        logging.warning("--rebuild set: deleting existing database %s", db_path)
        db_path.unlink()
    conn = sqlite3.connect(db_path)
    conn.execute("PRAGMA foreign_keys = ON;")
    return conn


def run_ddl(conn: sqlite3.Connection, ddl_dir: Path) -> None:
    scripts = sorted(ddl_dir.glob("*.sql"))
    if not scripts:
        raise FileNotFoundError(f"No .sql files found in {ddl_dir}")
    for script in scripts:
        logging.info("Executing DDL: %s", script.name)
        conn.executescript(script.read_text(encoding="utf-8"))
    conn.commit()


def seed_unknown_members(conn: sqlite3.Connection) -> None:
    loaded_at = dt.datetime.now().isoformat(timespec="seconds")
    for table, attrs in _DIMENSIONS_NEEDING_UNKNOWN.items():
        key_col = _DIM_KEY_COLUMN[table]
        columns = [key_col, *attrs.keys(), "record_loaded_at"]
        values = [-1, *attrs.values(), loaded_at]
        placeholders = ", ".join("?" for _ in columns)
        sql = (
            f"INSERT OR REPLACE INTO {table} ({', '.join(columns)}) "
            f"VALUES ({placeholders})"
        )
        conn.execute(sql, values)
    conn.commit()
    logging.info("Seeded 'Unknown' (-1) members into %d dimensions",
                 len(_DIMENSIONS_NEEDING_UNKNOWN))


def _fiscal_year_quarter(date: dt.date, fy_start_month: int) -> tuple[int, int]:
    month_offset = (date.month - fy_start_month) % 12
    fiscal_quarter = month_offset // 3 + 1
    fiscal_year = date.year if date.month >= fy_start_month else date.year - 1
    if fy_start_month == 1:
        fiscal_year = date.year
    return fiscal_year, fiscal_quarter


def populate_calendar(conn: sqlite3.Connection, cfg: dict) -> int:
    cal = cfg["calendar"]
    start = dt.date.fromisoformat(cal["start_date"])
    end = dt.date.fromisoformat(cal["end_date"])
    fy_start = int(cal.get("fiscal_year_start_month", 1))

    conn.execute(
        "INSERT OR REPLACE INTO dim_calendar "
        "(date_key, full_date, year, quarter, month, month_name, day, "
        " day_of_week, day_name, week_of_year, is_weekend, is_month_end, "
        " fiscal_year, fiscal_quarter) "
        "VALUES (-1, NULL, NULL, NULL, NULL, 'Unknown', NULL, NULL, "
        " 'Unknown', NULL, 0, 0, NULL, NULL)"
    )

    rows = []
    current = start
    one_day = dt.timedelta(days=1)
    while current <= end:
        next_day = current + one_day
        is_month_end = 1 if next_day.month != current.month else 0
        fiscal_year, fiscal_quarter = _fiscal_year_quarter(current, fy_start)
        rows.append((
            int(current.strftime("%Y%m%d")),
            current.isoformat(),
            current.year,
            (current.month - 1) // 3 + 1,
            current.month,
            current.strftime("%B"),
            current.day,
            current.weekday(),
            current.strftime("%A"),
            int(current.strftime("%W")),
            1 if current.weekday() >= 5 else 0,
            is_month_end,
            fiscal_year,
            fiscal_quarter,
        ))
        current = next_day

    conn.executemany(
        "INSERT OR REPLACE INTO dim_calendar "
        "(date_key, full_date, year, quarter, month, month_name, day, "
        " day_of_week, day_name, week_of_year, is_weekend, is_month_end, "
        " fiscal_year, fiscal_quarter) "
        "VALUES (?,?,?,?,?,?,?,?,?,?,?,?,?,?)",
        rows,
    )
    conn.commit()
    logging.info("Populated dim_calendar with %d dates (%s to %s)",
                 len(rows), start, end)
    return len(rows)


def report_inventory(conn: sqlite3.Connection) -> None:
    tables = [r[0] for r in conn.execute(
        "SELECT name FROM sqlite_master WHERE type='table' ORDER BY name"
    )]
    logging.info("Warehouse contains %d tables:", len(tables))
    for t in tables:
        count = conn.execute(f"SELECT COUNT(*) FROM {t}").fetchone()[0]
        logging.info("    %-26s %8d rows", t, count)


def main(argv: list[str] | None = None) -> int:
    parser = argparse.ArgumentParser(description="Build the RCM SQLite warehouse.")
    parser.add_argument("--config", default="config/warehouse.yml", type=Path)
    parser.add_argument("--rebuild", action="store_true",
                        help="Delete and recreate the database from scratch.")
    args = parser.parse_args(argv)

    cfg = load_config(args.config)
    log_file = cfg.get("logging", {}).get("file")
    configure_logging(cfg.get("logging", {}).get("level", "INFO"),
                      Path(log_file) if log_file else None)

    db_path = Path(cfg["paths"]["database"])
    ddl_dir = Path(cfg["paths"]["ddl_dir"])

    logging.info("=== Phase 4.0 warehouse build started ===")
    conn = connect(db_path, args.rebuild)
    try:
        run_ddl(conn, ddl_dir)
        seed_unknown_members(conn)
        populate_calendar(conn, cfg)
        report_inventory(conn)
    finally:
        conn.close()
    logging.info("=== Warehouse build complete: %s ===", db_path)
    return 0


if __name__ == "__main__":
    raise SystemExit(main())