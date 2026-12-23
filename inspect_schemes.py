
import json

with open("data/schemes.json", "r", encoding="utf-8") as file:
    schemes = json.load(file)

keywords = [
    "agriculture",
    "farmer",
    "farming",
    "agricultural",
    "seed",
    "crop",
    "irrigation"
]

matched_schemes = []

for scheme in schemes:
    searchable_text = json.dumps(
        scheme,
        ensure_ascii=False
    ).lower()

    if any(keyword in searchable_text for keyword in keywords):
        matched_schemes.append(scheme)

output_file = "data/agriculture_schemes.txt"

with open(output_file, "w", encoding="utf-8") as file:
    for index, scheme in enumerate(matched_schemes, start=1):
        name = scheme.get("scheme_name", "Unknown")
        department = scheme.get("department", "Not available")

        file.write(f"{index}. {name}\n")
        file.write(f"Department: {department}\n")
        file.write("-" * 60 + "\n")

print(f"Total matching schemes: {len(matched_schemes)}")
print(f"Scheme list saved to: {output_file}")
