import sys
import json
import re


def extract_patch(text):
    patch = {}

    # ----------------------------
    # Detect Business Hours Update
    # ----------------------------
    hours_match = re.search(
        r'(\d{1,2})\s*AM\s*to\s*(\d{1,2})\s*PM\s*(EST|PST|CST|MST)?',
        text,
        re.IGNORECASE
    )

    if hours_match:
        start_hour = int(hours_match.group(1))
        end_hour = int(hours_match.group(2))
        timezone = hours_match.group(3) if hours_match.group(3) else "EST"

        patch["business_hours"] = {
            "start": f"{start_hour:02d}:00",
            "end": f"{end_hour + 12:02d}:00",
            "timezone": timezone
        }

    # ----------------------------
    # Detect Emergency Updates
    # ----------------------------
    emergency_keywords = []

    if "gas" in text.lower():
        emergency_keywords.append("Gas leaks")

    if "burst pipe" in text.lower():
        emergency_keywords.append("Burst pipes")

    if emergency_keywords:
        patch["emergency_definition"] = emergency_keywords

    return patch


def main():
    filepath = sys.argv[1]

    with open(filepath, "r") as f:
        text = f.read()

    patch = extract_patch(text)

    print(json.dumps(patch))


if __name__ == "__main__":
    main()