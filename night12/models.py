"""Classes for Power Platform inventory items."""

import csv
from dataclasses import dataclass, field
from datetime import date
from pathlib import Path

STALE_DAYS = 120


@dataclass(frozen=True)
class Resource:
    """One app or flow. frozen=True makes it immutable, like a C# record."""

    name: str
    type: str
    environment: str
    last_modified: date
    owner: str = "(no owner)"
    state: str = "On"

    def days_since_change(self, today: date) -> int:
        return (today - self.last_modified).days

    def is_stale(self, today: date, days: int = STALE_DAYS) -> bool:
        return self.days_since_change(today) > days

    @classmethod
    def from_row(cls, row: dict[str, str]) -> Resource:
        """Factory: build a Resource from one CSV row."""
        return cls(
            name=row["name"],
            type=row["type"],
            environment=row["environment"],
            last_modified=date.fromisoformat(row["last_modified"]),
            owner=row["owner"] or "(no owner)",
            state=row["state"],
        )


def load_resources(path: Path) -> list[Resource]:
    with path.open(newline="", encoding="utf=-8") as f:
        return [Resource.from_row(row) for row in csv.DictReader(f)]


@dataclass
class Environment:
    """A plain class, written the long way (no dataclass)."""

    name: str
    region: str = "UK"
    resources: list[Resource] = field(default_factory=list[Resource], repr=False)

    def add(self, resource: Resource) -> None:
        self.resources.append(resource)

    @property
    def count(self) -> int:
        return len(self.resources)

    def __repr__(self) -> str:
        return f"Environment (name={self.name!r}, region={self.region!r}, count={self.count})"
