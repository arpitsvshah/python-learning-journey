"""Load the app/flow inventory from a CSV file."""

import csv
from datetime import date
from pathlib import Path
from typing import TypedDict


class Resource(TypedDict):
    name: str
    type: str
    environment: str
    owner: str
    last_modified: date
    state: str


def load_inventory(path: Path) -> list[Resource]:
    """Read the CSV and return one Resource per row."""
    with path.open(newline="", encoding="utf-8") as f:
        return [
            Resource(
                name=row["name"],
                type=row["type"],
                environment=row["environment"],
                owner=row["owner"] or "(no owner)",
                last_modified=date.fromisoformat(row["last_modified"]),
                state=row["state"],
            )
            for row in csv.DictReader(f)
        ]