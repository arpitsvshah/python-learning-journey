from typing import TypedDict


class App(TypedDict):
    name: str
    type: str
    owner: str
    env: str
    connectors: list[str]


apps:list[App] = [
    {"name": "Leave Request",   "type": "Canvas",       "owner": "alice", "env": "PROD", "connectors": ["SharePoint", "Office 365 Users"]},
    {"name": "Expense Claims",  "type": "Model-driven", "owner": "bob",   "env": "PROD", "connectors": ["Dataverse"]},
    {"name": "Asset Tracker",   "type": "Canvas",       "owner": "alice", "env": "DEV",  "connectors": ["SharePoint", "SQL Server"]},
    {"name": "Visitor Sign-in", "type": "Canvas",       "owner": "carol", "env": "PROD", "connectors": ["Dataverse", "HTTP"]},
    {"name": "test", "type":"Canvas", "owner":"alice", "env":"PROD", "connectors":["Excel Online (Business)"]}
]

print(f"total apps: {len(apps)}")
print(f"first app: {apps[0]["name"]} (Owner: {apps[0]["owner"]})")
print(f"Last app: {apps[-1]["name"]}")

# 1. Every unique connector in use (a set removes duplicates)
allconnectors:set[str] = set()
for app in apps: allconnectors.update(app["connectors"])
print(f"Connectors in use: {sorted(allconnectors)}")

# 2. Flag premium connectors using set intersection
PREMIUM = {"Dataverse","HTTP","SQL Server"}
for app in apps: 
    premium_used = PREMIUM & set(app["connectors"])
    if premium_used: print(f"\"{app["name"]}\" uses premium connector(s) {', '.join(sorted(premium_used))}")

# 3. Count apps per owner (a dict used as a counter)
apps_per_owner:dict[str,int] = {}
for app in apps:
    owner = app["owner"]
    apps_per_owner[owner] = apps_per_owner.get(owner,0) + 1
print(f"""Apps per owner:
      {apps_per_owner}""")

# 4. A tuple as a fixed record, unpacked
env_info = ("PROD","UK SOUTH", True)
env_name, region, is_managed = env_info
print(f"{env_name} is in {region}, managed {is_managed}")

#Print only the names of the PROD apps. Loop through the apps and use if app["env"] == "PROD":.
print("Production Apps:")
for app in apps:
    if app["env"] == "PROD":
        print(f"{app["name"]}")

#Challenge: find the owners who have apps in both PROD and DEV. Hint: build two sets, prod_owners and dev_owners, then use &.
prod_owners:set[str] = set()
dev_owners:set[str] = set()
for app in apps:
    if app["env"] == "PROD":
        prod_owners.add(app["owner"])
    elif app["env"] == "DEV":
        dev_owners.add(app["owner"])
    else:
        print(f"Skipping {app['name']} ({app['env']})")
print(f"Prod Owners: {', '.join(prod_owners)}")
print(f"Dev Owners: {', '.join(dev_owners)}")
print(f"Owners in Dev and Prod both: {', '.join(dev_owners & prod_owners)}")
