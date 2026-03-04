import sys
import json
import os
import datetime


def deep_update(original, updates):
    for key, value in updates.items():
        if isinstance(value, dict) and key in original:
            original[key].update(value)
        else:
            original[key] = value
    return original


def get_next_version(account_path):
    versions = [
        d for d in os.listdir(account_path)
        if d.startswith("v")
    ]

    if not versions:
        return "v1"

    versions.sort()
    latest = versions[-1]
    number = int(latest[1:])
    return f"v{number + 1}"


def main():
    account_id = sys.argv[1]
    patch_json = sys.argv[2]

    patch = json.loads(patch_json)

    account_path = f"outputs/accounts/{account_id}"
    next_version = get_next_version(account_path)

    previous_version_number = int(next_version[1:]) - 1
    previous_version = f"v{previous_version_number}"

    previous_memo_path = f"{account_path}/{previous_version}/memo.json"
    new_version_dir = f"{account_path}/{next_version}"

    os.makedirs(new_version_dir, exist_ok=True)

    # Load previous memo
    with open(previous_memo_path, "r") as f:
        memo = json.load(f)

    # Apply patch
    updated_memo = deep_update(memo, patch)

    # Save new memo
    with open(f"{new_version_dir}/memo.json", "w") as f:
        json.dump(updated_memo, f, indent=2)

    # Save changelog
    change_record = {
        "timestamp": datetime.datetime.utcnow().isoformat(),
        "account_id": account_id,
        "base_version": previous_version,
        "new_version": next_version,
        "changes": patch
    }

    with open(f"{new_version_dir}/changes.json", "w") as f:
        json.dump(change_record, f, indent=2)

    print(f"{next_version}_created")


if __name__ == "__main__":
    main()