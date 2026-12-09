# Night 2 - Power Platform environment request (console version)
PREFIX = "DEV-"
maker = input("Your name:").strip()
env_name = input("Environment Name:").strip().upper()
user_count = int(input("Number of users:"))
needs_premium = input("Need Premium connector? (Y/N)").strip().lower() == "y"

# naming convention check
if not env_name.startswith(PREFIX): env_name = PREFIX + env_name

summary = f"""
---Environment Request---
Maker: {maker}
Name: {env_name}
Environment's first 3 char: {env_name[:3]}
Users: {user_count}
Needs admin approval: {"Yes" if user_count > 50 else "No"}
Premium: {"Yes" if needs_premium else "No" }
Name size: {len(env_name)} characters
"""

print(summary)