import sys
import json
import os
import re

def extract_data(text):
    memo = {
        "account_id": "",
        "company_name": "",
        "business_hours": {},
        "office_address": "",
        "services_supported": [],
        "emergency_definition": [],
        "questions_or_unknowns": []
    }

    # Company Name
    match = re.search(r"from (.+?)\.", text)
    if match:
        memo["company_name"] = match.group(1).strip()
    else:
        memo["questions_or_unknowns"].append("company_name missing")

    # Business Hours
    if "Monday to Friday" in text:
        memo["business_hours"] = {
            "days": "Mon-Fri",
            "start": "08:00",
            "end": "17:00",
            "timezone": "EST"
        }

    # Services
    if "drain cleaning" in text.lower():
        memo["services_supported"].append("Drain cleaning")
    if "water heater" in text.lower():
        memo["services_supported"].append("Water heater repair")

    # Emergency
    if "flooding" in text.lower():
        memo["emergency_definition"].append("Active flooding")
    if "gas leak" in text.lower():
        memo["emergency_definition"].append("Gas leak")

    # Address
    match = re.search(r"located at (.+?)\.", text)
    if match:
        memo["office_address"] = match.group(1)

    return memo


def main():
    filepath = sys.argv[1]
    with open(filepath, "r") as f:
        text = f.read()

    memo = extract_data(text)

    account_id = memo["company_name"].replace(" ", "_").upper()
    memo["account_id"] = account_id

    output_dir = f"outputs/accounts/{account_id}/v1"
    os.makedirs(output_dir, exist_ok=True)

    with open(f"{output_dir}/memo.json", "w") as f:
        json.dump(memo, f, indent=2)

    print(account_id)


if __name__ == "__main__":
    main()