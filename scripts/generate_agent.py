import sys
import json
import os

def get_latest_version(account_path):
    versions = [
        d for d in os.listdir(account_path)
        if d.startswith("v")
    ]
    versions.sort()
    return versions[-1]

def main():
    account_id = sys.argv[1]
    account_path = f"outputs/accounts/{account_id}"

    latest_version = get_latest_version(account_path)
    memo_path = f"{account_path}/{latest_version}/memo.json"

    with open(memo_path, "r") as f:
        memo = json.load(f)

    agent_spec = {
        "account_id": account_id,
        "version": latest_version,
        "business_hours": memo.get("business_hours"),
        "emergency_definition": memo.get("emergency_definition"),
        "call_transfer_rules": memo.get("call_transfer_rules"),
        "knowledge_base": memo.get("knowledge_base")
    }

    with open(f"{account_path}/{latest_version}/agent_spec.json", "w") as f:
        json.dump(agent_spec, f, indent=2)

    print("agent_generated")

if __name__ == "__main__":
    main()