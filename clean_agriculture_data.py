
import csv
import json
import os

# Input and output paths
INPUT_FILE = "data/tn_agriculture_schemes_reviewed.csv"
OUTPUT_JSON = "data/clean_agriculture_schemes.json"
OUTPUT_TXT = "data/clean_agriculture_schemes.txt"

valid_schemes = []

print("Reading reviewed agriculture schemes...")

with open(INPUT_FILE, "r", encoding="utf-8-sig", newline="") as file:
    reader = csv.DictReader(file)

    for row in reader:
        status = row.get("review_status", "").strip().lower()

        if status == "valid":
            valid_schemes.append({
                "scheme_name": row.get("scheme_name", "").strip(),
                "department": row.get("department", "").strip(),
                "scheme_details": row.get("scheme_details", "").strip(),
                "source_url": row.get("source_url", "").strip()
            })

# Save clean JSON
with open(OUTPUT_JSON, "w", encoding="utf-8") as file:
    json.dump(valid_schemes, file, indent=4, ensure_ascii=False)

# Save readable text
with open(OUTPUT_TXT, "w", encoding="utf-8") as file:
    for index, scheme in enumerate(valid_schemes, start=1):
        file.write(f"SCHEME {index}\n")
        file.write(f"Scheme Name: {scheme['scheme_name']}\n")
        file.write(f"Department: {scheme['department']}\n")
        file.write(f"Details: {scheme['scheme_details']}\n")
        file.write(f"Source URL: {scheme['source_url']}\n")
        file.write("-" * 70 + "\n")

print("\nCLEAN DATASET CREATED")
print("-" * 40)
print(f"Total valid schemes: {len(valid_schemes)}")
print(f"JSON saved: {OUTPUT_JSON}")
print(f"Text saved: {OUTPUT_TXT}")
