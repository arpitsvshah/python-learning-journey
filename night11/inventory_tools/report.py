"""Summaries of the inventory, printed with rich."""

from collections import Counter
from datetime import date
from typing import Literal

from rich.console import Console
from rich.table import Table

from .loader import Resource

STALE_DAYS = 90
Field = Literal["type", "environment", "owner", "state"]


def days_since_change(r: Resource, today: date) -> int:
    return (today - r["last_modified"]).days


def count_by(resources: list[Resource], field: Field) -> Counter[str]:
    return Counter(r[field] for r in resources)


def print_owner_summary(resources: list[Resource]) -> None:
    owners_app = Counter(r["owner"] for r in resources if r["type"] == "App")
    owners_flow = Counter(r["owner"] for r in resources if r["type"] == "Flow")

    owners = sorted(
        set(owners_app) | set(owners_flow),
        key=lambda owner: (-(owners_app[owner] + owners_flow[owner]), owner),
    )

    table = Table(title="Power Platform inventory by Owners")
    table.add_column("Owner")
    table.add_column("Apps", justify="right")
    table.add_column("Flows", justify="right")

    for owner in owners:
        table.add_row(owner, str(owners_app[owner]), str(owners_flow[owner]))
    Console().print(table)


def print_inventory(resources: list[Resource], today: date) -> None:
    table = Table(title="Power Platform inventory (sample data)")
    for col in ("Name", "Type", "Env", "Owner"):
        table.add_column(col)
    table.add_column("Days since change", justify="right")

    for r in sorted(resources, key=lambda r: r["last_modified"]):
        days = days_since_change(r, today)
        table.add_row(
            r["name"],
            r["type"],
            r["environment"],
            r["owner"],
            str(days),
            style="red" if days > STALE_DAYS else "",
        )
    Console().print(table)
