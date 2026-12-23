
import json
import os

FILE_PATH = "data/schemes.json"

# 1. Check whether file exists
if not os.path.exists(FILE_PATH):
    print("Scheme JSON file not found!")
    exit()

# 2. Load JSON data
with open(FILE_PATH, "r", encoding="utf-8") as file:
    schemes = json.load(file)

print("=" * 60)
print("GOVERNMENT SCHEME DATA VALIDATION")
print("=" * 60)

print("\nTotal scheme records:", len(schemes))

# 3. Check required fields
missing_names = 0
missing_departments = 0
missing_details = 0
missing_urls = 0
empty_content = 0

for scheme in schemes:

    if not scheme.get("scheme_name"):
        missing_names += 1

    if not scheme.get("department"):
        missing_departments += 1

    if not scheme.get("scheme_details"):
        missing_details += 1

    if not scheme.get("source_url"):
        missing_urls += 1

    if not scheme.get("full_text", "").strip():
        empty_content += 1

# 4. Display validation results
print("\nDATA QUALITY REPORT")

print("Missing scheme names:", missing_names)
print("Missing departments:", missing_departments)
print("Missing scheme details:", missing_details)
print("Missing source URLs:", missing_urls)
print("Empty page content:", empty_content)

# 5. Display first 3 schemes
print("\nSAMPLE SCHEME RECORDS")

for index, scheme in enumerate(schemes[:3], start=1):

    print("\n" + "-" * 50)

    print("Record:", index)
    print("Scheme:", scheme.get("scheme_name"))
    print("Department:", scheme.get("department"))
    print("Source:", scheme.get("source_url"))

    print("\nAvailable details:")

    for key, value in scheme.get("scheme_details", {}).items():
        print(f"{key}: {value[:200]}")

    print("\nFull text length:",
          len(scheme.get("full_text", "")))

print("\n" + "=" * 60)
print("VALIDATION COMPLETED")
print("=" * 60)
