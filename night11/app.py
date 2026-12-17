from datetime import date
from pathlib import Path

from rich import print

from inventory_tools import count_by, load_inventory, print_inventory, print_owner_summary

DATA = Path(__file__).parent / "data" / "app.csv"


def main() -> None:
    resources = load_inventory(DATA)
    print_inventory(resources, today=date(2026, 12, 17))
    print_owner_summary(resources)
    print("By environment:", dict(count_by(resources, "environment")))


if __name__ == "__main__":
    main()
