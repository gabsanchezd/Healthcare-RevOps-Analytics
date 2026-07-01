from pathlib import Path
import pandas as pd

WORKQUEUE_PATH = Path("data/source_systems/collector_workqueue/Collector_Workqueue_2026-06-01.csv")
AGING_PATH = Path("data/source_systems/collector_workqueue/Claim_Aging_Snapshot_2026-06-01.csv")

WORKQUEUE_OUTPUT = Path("data/processed/cleaned_collector_workqueue.csv")
AGING_OUTPUT = Path("data/processed/cleaned_claim_aging.csv")
ERROR_PATH = Path("data/errors/collector_quality_issues.csv")


def clean_collector_workqueue():
    workqueue = pd.read_csv(WORKQUEUE_PATH)
    aging = pd.read_csv(AGING_PATH)

    for df in [workqueue, aging]:
        df.columns = (
            df.columns
            .str.strip()
            .str.lower()
            .str.replace(" ", "_")
        )

    if "activity_date" in workqueue.columns:
        workqueue["activity_date"] = pd.to_datetime(workqueue["activity_date"], errors="coerce")

    if "snapshot_date" in aging.columns:
        aging["snapshot_date"] = pd.to_datetime(aging["snapshot_date"], errors="coerce")

    if "current_balance" in aging.columns:
        aging["current_balance"] = pd.to_numeric(aging["current_balance"], errors="coerce").fillna(0)

    if "days_outstanding" in aging.columns:
        aging["days_outstanding"] = pd.to_numeric(aging["days_outstanding"], errors="coerce").fillna(0)

    if "touches" in workqueue.columns:
        workqueue["touches"] = pd.to_numeric(workqueue["touches"], errors="coerce").fillna(0)

    quality_issues = pd.concat([
        workqueue[
            workqueue["activity_id"].isna() |
            workqueue["claim_id"].isna() |
            workqueue["collector_id"].isna() |
            workqueue["activity_date"].isna()
        ],
        aging[
            aging["claim_id"].isna() |
            aging["collector_id"].isna() |
            aging["snapshot_date"].isna() |
            (aging["current_balance"] < 0)
        ]
    ], ignore_index=True)

    workqueue = workqueue.drop_duplicates(subset=["activity_id"], keep="first")
    aging = aging.drop_duplicates(subset=["claim_id", "snapshot_date"], keep="first")

    WORKQUEUE_OUTPUT.parent.mkdir(parents=True, exist_ok=True)
    ERROR_PATH.parent.mkdir(parents=True, exist_ok=True)

    workqueue.to_csv(WORKQUEUE_OUTPUT, index=False)
    aging.to_csv(AGING_OUTPUT, index=False)
    quality_issues.to_csv(ERROR_PATH, index=False)

    print(f"Cleaned collector workqueue saved to {WORKQUEUE_OUTPUT}")
    print(f"Cleaned claim aging saved to {AGING_OUTPUT}")
    print(f"Workqueue rows: {len(workqueue):,}")
    print(f"Aging rows: {len(aging):,}")
    print(f"Quality issues exported: {len(quality_issues):,}")


if __name__ == "__main__":
    clean_collector_workqueue()