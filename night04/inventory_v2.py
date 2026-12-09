from collections import Counter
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

PREMIUM = {"SQL Server", "HTTP", "Dataverse"}

# 1. LIST comprehension: Where + Select
prod_names = [app["name"] for app in apps if app["env"] == "PROD"]
print(f"Production apps: {', '.join(prod_names)}")

# 2. SET comprehension with two 'for's: SelectMany + Distinct
all_connectors = {c for app in apps for c in app["connectors"]}
print(f"All connectors: {', '.join(all_connectors)}")

# 3. Your Night 3 challenge, now two lines
prod_owners = {app["owner"] for app in apps if app["env"] == "PROD"}
print(f"Prod owners: {', '.join(prod_owners)}")
dev_owners = {app["owner"] for app in apps if app["env"] == "DEV"}
print(f"Dev owners: {', '.join(dev_owners)}")

# 4. DICT comprehension: ToDictionary
connector_counts = {app["name"]: len(app["connectors"]) for app in apps}
print(f"Connector Counts: {connector_counts}")

# 5. Apps using any premium connector
premium_apps = [app["name"] for app in apps if PREMIUM & set(app["connectors"])]
print(f"Premium apps: {', '.join(premium_apps)}")

# 6. any() / all(): LINQ .Any() / .All()
uses_http = [app["name"] for app in apps if "HTTP" in app["connectors"]]
print(f"Apps using http: {', '.join(uses_http)}")

uses_http = any(["HTTP" in app["connectors"] for app in apps])
all_owned = all(app["owner"] for app in apps)
print(f"Any HTTP?         {uses_http}   All owned? {all_owned}")

# 7. Counter: GroupBy + Count, replacing your counting loop
apps_per_owner = Counter(app["owner"] for app in apps)
print(f"Apps per owner:   {dict(apps_per_owner)}")

# 8. sorted() with a lambda: OrderByDescending
ranked = sorted(apps, key=lambda app: len(app["connectors"]), reverse=True)
print("\nApps ranked by connector count:")
for rank, app in enumerate(ranked, start=1):
    print(f"  {rank}. {app['name']} ({len(app['connectors'])})")

# Canvas apps owned by alice.
apps_alice = [app["name"] for app in apps if app["owner"] == "alice"]
print(f"Apps owned by Alice: {', '.join(apps_alice)}")

# Challenge: build a dict that maps each owner to a list of their app names, like {"alice": ["Leave Request", "Asset Tracker"], ...}. Hint: a dict comprehension with a list comprehension inside it. Loop over the unique owners.
unique_owners = {app["owner"] for app in apps}
print(f"owners: {unique_owners}")

owners_apps = {
    owner: ", ".join([app["name"] for app in apps if app["owner"] == owner])
    for owner in unique_owners
}
print("\nOwners and apps")
for key, value in owners_apps.items():
    print(key, "=", value)
