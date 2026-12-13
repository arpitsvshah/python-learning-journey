# Night 7 - safe input + saving/loading the inventory as CSV
import csv
from pathlib import Path
from typing import TypedDict

DATA_FILE = Path(__file__).parent / "apps.csv"  # file next to this script


class App(TypedDict):
    name: str
    type: str
    owner: str
    env: str
    connectors: list[str]


apps: list[App] = [
    {
        "name": "Leave Request",
        "type": "Canvas",
        "owner": "alice",
        "env": "PROD",
        "connectors": ["SharePoint", "Office 365 Users"],
    },
    {
        "name": "Expense Claims",
        "type": "Model-driven",
        "owner": "bob",
        "env": "PROD",
        "connectors": ["Dataverse"],
    },
    {
        "name": "Asset Tracker",
        "type": "Canvas",
        "owner": "alice",
        "env": "DEV",
        "connectors": ["SharePoint", "SQL Server"],
    },
    {
        "name": "Visitor Sign-in",
        "type": "Canvas",
        "owner": "carol",
        "env": "PROD",
        "connectors": ["Dataverse", "HTTP"],
    },
    {
        "name": "test",
        "type": "Canvas",
        "owner": "alice",
        "env": "PROD",
        "connectors": ["Excel Online (Business)"],
    },
]
FIELDS = ["name", "type", "owner", "env", "connectors"]


def ask_int(prompt: str) -> int:
    """Keep asking until the user types a whole number"""
    while True:
        text = input(prompt)
        try:
            return int(text)
        except ValueError:
            print(f"'{text}' is not a whole number, try again.")


def ask_int_range(prompt: str, *, minimum: int, maximum: int) -> int:
    """Keep asking until the user types a whole number"""
    while True:
        number = ask_int(prompt)
        if minimum <= number <= maximum:
            return number

        print(f"'{number}' is not in range. Min={minimum} and Max={maximum}")


def save_apps(apps: list[App], path: Path) -> None:
    """Write apps to CSV. Connectors are joined with ';' into one column."""
    with path.open("w", newline="", encoding="utf-8") as f:
        writer = csv.DictWriter(f, fieldnames=FIELDS)
        writer.writeheader()
        for app in apps:
            writer.writerow({**app, "connectors": ";".join(app["connectors"])})


def load_apps(path: Path) -> list[App]:
    """Read apps back from CSV. Returns [] if the file doesn't exist."""
    try:
        with path.open(newline="", encoding="utf-8") as f:
            rows = list(csv.DictReader(f))
    except FileNotFoundError:
        print(f"No file at {path.name}, starting with an empty inventory.")
        return []

    return [
        App(
            name=row["name"],
            type=row["type"],
            owner=row["owner"],
            env=row["env"],
            connectors=row["connectors"].split(";") if row["connectors"] else [],
        )
        for row in rows
    ]


def main() -> None:
    # File not found exception
    load_apps(Path("missing.csv"))

    # Save apps to CSV
    save_apps(apps, DATA_FILE)
    print(f"Saved {len(apps)} apps to {DATA_FILE.name}")

    # Load apps from csv
    loaded = load_apps(DATA_FILE)
    print(
        f"Loaded {len(loaded)} apps. First: {loaded[0]['name']} -> {loaded[0]['connectors']}"
    )

    # Ask user until he enters whole number
    users = ask_int("How many users will the new app have? ")
    print(f"OK, {users} users.")

    # Challenge: add minimum and maximum keyword arguments to ask_int_range, so that ask_int_range("Users? ", minimum=1, maximum=5000) asks again when the number is out of range.
    credits = ask_int_range(
        "How many Copilot Credits do you need? ", minimum=25000, maximum=50000
    )
    print(f"OK, {credits} credits.")


if __name__ == "__main__":
    main()
