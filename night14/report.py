"""Night 14: group, merge and export the inventory to Excel."""

from pathlib import Path
import pandas as pd
from rich.pretty import pprint

HERE = Path(__file__).parent
INVENTORY = HERE / "data" / "inventory_sample.csv"
OWNERS = HERE / "data" / "owners.csv"
OUTPUT = HERE / "governance_report.xlsx"
TODAY = pd.Timestamp("2026-12-31")
STALE_DAYS = 90


def load_inventory(path: Path) -> pd.DataFrame:
    """Read the CSV export and add days_unused."""
    df = pd.read_csv(path, parse_dates=["last_used"])
    df["days_unused"] = (TODAY - df["last_used"]).dt.days
    return df


def cleanup_candidates(df: pd.DataFrame) -> pd.DataFrame:
    """PROD items that are stale and either have no owner or are Off."""
    is_prod = df["environment"] == "PROD"
    return df[
        is_prod
        & df["days_unused"].gt(STALE_DAYS)
        & (df["owner"].isna() | df["state"].eq("Off"))
    ]


def summary_by_environment(df: pd.DataFrame) -> pd.DataFrame:
    """One row per environment: how many items, and the longest unused."""
    return df.groupby("environment", as_index=False).agg(
        items=("name", "count"), max_days_unused=("days_unused", "max")
    )


def add_owner_details(df: pd.DataFrame, owners: pd.DataFrame) -> pd.DataFrame:
    """Left join: keep every resource, add department and status."""
    return df.merge(owners, on="owner", how="left", validate="m:1")


def main() -> None:
    df = load_inventory(INVENTORY)
    owners = pd.read_csv(OWNERS)

    print("\n# 1. Items per environment")
    print(df.groupby("environment").size())

    print("\n# 2. Items per owner (blank owners included)")
    print(df.groupby("owner", dropna=False).size())

    print("\n# 3. Summary by environment")
    summary = summary_by_environment(df)
    print(summary)

    print("\n# 4. Inventory with owner details")
    full = add_owner_details(df, owners)
    print(full[["name", "owner", "department", "status"]])

    print("\n# 5. Cleanup candidates")
    print(cleanup_candidates(df))

    print("\n# 5. One workbook, three sheets")
    with pd.ExcelWriter(OUTPUT, datetime_format="yyyy-mm-dd") as writer:
        summary.to_excel(writer, sheet_name="summary", index=False)
        full.to_excel(writer, sheet_name="Inventory", index=False)
        cleanup_candidates(full).to_excel(writer, sheet_name="cleanup", index=False)
    print(f"\n Saved {OUTPUT.name} with three sheets: summary, Inventory, cleanup.")

    print("\n Challenge 1: Leavers: list everything owned by someone whose status is Left. Expect 2 rows.")
    leavers = full.query("status == 'Left'")
    print(leavers[["name", "owner", "department", "status"]])

    print("\n Challenge 2: By department: count items per department, including blanks. Expect Finance 6 and three groups of 2.")
    by_dept = full.groupby("department", dropna=False).size().reset_index(name="count")
    print(by_dept)

    print("\n Challenge 3: Export: add your leavers as a fourth sheet called Leavers.")
    with pd.ExcelWriter(OUTPUT, datetime_format="yyyy-mm-dd", mode="a") as writer:
        leavers.to_excel(writer, sheet_name="Leavers", index=False)

if __name__ == "__main__":
    main()
