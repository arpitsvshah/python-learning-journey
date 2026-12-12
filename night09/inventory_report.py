# Night 9 - Power Platform inventory report from a CSV export (sample data)
import csv
from collections import Counter
from datetime import date
from pathlib import Path
from typing import Literal, TypedDict

DATA_FILE = Path(__file__).parent / "inventory_sample.csv"
STALE_DAYS = 90


class Resource(TypedDict):
    type: str
    name: str
    owner: str
    environment: str
    state: str
    last_used: date
    connectors: list[str]


def load_inventory(path: Path) -> list[Resource]:
    """Read the CSV export into typed rows. Rows with a bad date are skipped."""
    resources: list[Resource] = []
    with path.open(newline="", encoding="utf-8") as f:
        for line_no, row in enumerate(csv.DictReader(f), start=2):
            try:
                last_used = date.fromisoformat(row["last_used"])
            except ValueError:
                print(f"⚠ Line {line_no}: bad date '{row['last_used']}', skipped")
                continue
            resources.append(
                Resource(
                    type=row["type"],
                    name=row["name"],
                    owner=row["owner"].strip(),
                    environment=row["environment"],
                    state=row["state"],
                    last_used=last_used,
                    connectors=(
                        row["connectors"].split(";") if row["connectors"] else []
                    ),
                )
            )
    return resources


def count_by(
    resources: list[Resource], field: Literal["type", "owner", "environment"]
) -> Counter[str]:
    """Count resources by one field. Empty values are shown as '(none)'."""
    return Counter(r[field] or "(none)" for r in resources)


def stale(
    resources: list[Resource], today: date, days: int = STALE_DAYS
) -> list[Resource]:
    """Resources not used for more than `days` days."""
    return [r for r in resources if (today - r["last_used"]).days > STALE_DAYS]


def orphaned(resources: list[Resource]) -> list[Resource]:
    """Resources with no owner"""
    return [r for r in resources if not r["owner"]]


def print_counter(title: str, counter: Counter[str]) -> None:
    print(f"\n{title}")
    for key, count in counter.most_common():
        print(f"    {key:<12} {count}")


def cleanup_candidates(resources: list[Resource], today: date) -> list[Resource]:
    """PROD resources that are stale and either orphaned or turned off."""
    return [
        r
        for r in stale(resources, today)
        if r["environment"] == "PROD" and (not r["owner"] or r["state"] == "Off")
    ]


def main() -> None:
    try:
        resources = load_inventory(DATA_FILE)
    except FileNotFoundError:
        print(
            f"Can't find {DATA_FILE.name}. Put the sample csv file next to this script."
        )
        return

    today = date.today()
    apps = [r for r in resources if r["type"] == "App"]
    flows = [r for r in resources if r["type"] == "Flow"]

    print(f"Inventory: {len(apps)} apps, {len(flows)} flows")
    print_counter("By environment:", count_by(resources, "environment"))
    print_counter("By owner:", count_by(resources, "owner"))

    print(f"\nFlows turned off ({sum(f['state'] == 'Off' for f in flows)}):")
    for flow in flows:
        if flow["state"] == "Off":
            print(f"    Flow name: {flow['name']} ({flow['owner'] or "no owner"})")

    print(f"\nNot used in {STALE_DAYS} days:")
    for r in stale(resources, today):
        age = (today - r["last_used"]).days
        print(
            f"    {r['type']:<5} {r['name']:<20} last used {r['last_used']} ({age} days ago)"
        )

    print("\nOrphaned (no owner):")
    for r in orphaned(resources):
        print(f"    {r['type']:<5} {r['name']:<20} in {r['environment']}")

    print("\nCandidates for cleanup:")
    for r in cleanup_candidates(resources, today):
        print(f"    {r['type']:<5} {r['name']:<20} in {r['environment']}")


if __name__ == "__main__":
    main()
