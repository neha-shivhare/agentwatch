import json

with open("sample_config.json") as f:
    config = json.load(f)

print("Agent:", config["agent_name"])
print("Permissions:", config["permissions"])


risky = ["admin_access", "delete_orders"]

for p in config["permissions"]:
    if p in risky:
        print("RISK:", p, "is too much access")

    key = config["api_key"]

if key.startswith("sk-"):
    print("SECRET FOUND: api_key is written in the file")
