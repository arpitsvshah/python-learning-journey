# Night 6 - inventory logic as reusable, typed functions

from typing import TypedDict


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

PREMIUM = frozenset(
    {"SQL Server", "HTTP", "Dataverse"}
)  # frozenset = an immutable set, safe as a default


def filter_by_env(apps: list[App], env: str = "PROD") -> list[App]:
    """Return the apps in one environment (PROD by default)."""
    return [app for app in apps if app["env"] == env]


def unique_connectors(apps: list[App]) -> set[str]:
    """Every connector used by at least one app."""
    return {c for app in apps for c in app["connectors"]}


def premium_apps(apps: list[App], premium: frozenset[str] = PREMIUM) -> list[str]:
    """Names of apps that use at least one premium connector."""
    return [app["name"] for app in apps if premium & set(app["connectors"])]


def apps_by_owner(apps: list[App]) -> dict[str, list[str]]:
    """Map each owner to the names of their apps."""
    result: dict[str, list[str]] = {}
    for app in apps:
        result.setdefault(app["owner"], []).append(app["name"])
    return result


def env_summary(apps: list[App], env: str) -> tuple[int, int]:
    """Return (app count, premium app count) for one environment."""
    env_apps = filter_by_env(apps, env)
    return len(env_apps), len(premium_apps(env_apps))


def apps_using(apps: list[App], connector: str) -> list[str]:
    """Names of apps that uses  provided connector"""
    return [app["name"] for app in apps if connector in app["connectors"]]


def main() -> None:
    print(f"PROD apps:  {[a['name'] for a in filter_by_env(apps)]}")
    print(f"DEV apps:   {[a['name'] for a in filter_by_env(apps, env='DEV')]}")
    print(f"Connectors: {sorted(unique_connectors(apps))}")
    print(f"Premium:    {premium_apps(apps)}")
    print(f"HTTP only:  {premium_apps(apps, premium=frozenset({'HTTP'}))}")
    print(f"By owner:   {apps_by_owner(apps)}")
    print(f"Apps using SharePoint:   {apps_using(apps,"SharePoint")}")

    count, premium_count = env_summary(apps, "PROD")
    print(f"PROD: {count} apps, {premium_count} use premium connectors")


if __name__ == "__main__":
    main()
