
import json
import csv
import os

INPUT_FILE = "data/schemes.json"
OUTPUT_FILE = "data/agriculture_review.csv"

KEYWORDS = [
    "farmer", "farm", "seed", "paddy", "maize",
    "oilseed", "oilpalm", "pulses", "crop",
    "gypsum", "plant protection", "rhizobium",
    "soil", "minikit", "pest", "irrigation",
    "horticulture", "tractor", "power tiller",
    "groundnut", "agriculture"
]

def get_text(value):
    if isinstance(value, dict):
        return " ".join(
            f"{key}: {get_text(val)}"
            for key, val in value.items()
        )
    if isinstance(value, list):
        return " ".join(get_text(item) for item in value)
    return str(value) if value is not None else ""

with open(INPUT_FILE, "r", encoding="utf-8") as file:
    schemes = json.load(file)

review_rows = []

for scheme in schemes:
    scheme_name = scheme.get("scheme_name", "")
    details = scheme.get("scheme_details", {})
    full_text = scheme.get("full_text", "")

    searchable_text = (
        scheme_name + " " +
        get_text(details) + " " +
        full_text
    ).lower()

    if any(keyword in searchable_text for keyword in KEYWORDS):
        review_rows.append({
            "scheme_name": scheme_name,
            "department": scheme.get("department", ""),
            "scheme_details": get_text(details),
            "source_url": scheme.get("source_url", ""),
            "review_status": "",
            "review_notes": ""
        })

os.makedirs("data", exist_ok=True)

with open(OUTPUT_FILE, "w", newline="", encoding="utf-8-sig") as file:
    fieldnames = [
        "scheme_name",
        "department",
        "scheme_details",
        "source_url",
        "review_status",
        "review_notes"
    ]

    writer = csv.DictWriter(file, fieldnames=fieldnames)
    writer.writeheader()
    writer.writerows(review_rows)

print("=" * 50)
print("AGRICULTURE SCHEME REVIEW FILE CREATED")
print("=" * 50)
print("Total schemes:", len(review_rows))
print("Saved to:", OUTPUT_FILE)
print("Original schemes.json was not modified.")
