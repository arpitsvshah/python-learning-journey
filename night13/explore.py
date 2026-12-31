"""Night 13: first look at pandas with the sample inventory."""

from pathlib import Path
import pandas as pd

DATA = Path(__file__).parent / "data" / "inventory_sample.csv"
TODAY = pd.Timestamp("2026-12-30")
STALE_DAYS = 90


def load_inventory(path: Path) -> pd.DataFrame:
    """Read the CSV export; last_used becomes a real date column."""
    return pd.read_csv(path, parse_dates=["last_used"])


def main() -> None:
    df = load_inventory(DATA)

    # 1. Look before you touch
    print("# 1. Look before you touch")
    print(df.head(3))
    print(df.shape)
    df.info()

    # 2. Select columns
    print("\n# 2. Select columns")
    print(df["name"].head(3))
    print(df[["name", "owner"]].head(3))

    # 3. Filter rows
    print("\n# 3. Filter rows")
    is_prod = df["environment"] == "PROD"
    print(is_prod.head(3))
    print(df[is_prod].shape)

    off_flows = df[(df["type"] == "Flow") & (df["state"] == "Off")]
    print(off_flows[["name", "owner"]])

    # 4. Missing values
    print("\n# 4. Missing values")
    print(df.loc[df["owner"].isna(), ["name", "owner"]])

    # 5. A calculated column, then filter and sort on it
    print("\n# 5. A calculated column, then filter and sort on it")
    df["days_unused"] = (TODAY - df["last_used"]).dt.days
    stale = df[df["days_unused"] > STALE_DAYS]
    print(
        stale.sort_values("days_unused", ascending=False)[
            ["name", "environment", "days_unused"]
        ]
    )

    # Challenge 1: Alice or Dave in PROD: list their resources using .isin([...]). Expect 4 rows.
    print("\nChallenge 1: Alice or Dave in PROD: list their resources using .isin([...]). Expect 4 rows.")
    print(df[(df["environment"] == "PROD") & (df["owner"].str.lower().isin(["alice", "dave"]))])

    # Challenge 2: SharePoint users: list everything that uses SharePoint, using .str.contains(...). Expect 5 rows.
    print("\nChallenge 2: SharePoint users: list everything that uses SharePoint, using .str.contains(...). Expect 5 rows.")
    print(df[df["connectors"].str.contains("SharePoint", case=False, na=False)])

    # Challenge 3: cleanup_candidates(df): return PROD items that are stale and either have no owner or are Off. Expect only Timesheet Export. Watch your brackets around the "or" part.
    print("\nChallenge 3: cleanup_candidates(df): return PROD items that are stale and either have no owner or are Off. Expect only Timesheet Export. Watch your brackets around the 'or' part.")
    cleanup_candidates = df[is_prod & (df["days_unused"] > STALE_DAYS) & ((df["owner"].isna()) | (df["state"] == "Off"))]
    print(cleanup_candidates[["name", "environment", "days_unused", "owner", "state"]])


if __name__ == "__main__":
    main()
