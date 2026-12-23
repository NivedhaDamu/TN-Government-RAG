
import json

with open("data/schemes.json", "r", encoding="utf-8") as file:
    schemes = json.load(file)

keywords = [
    "farmer", "farm", "seed", "paddy", "maize",
    "oilseed", "oilpalm", "pulses", "crop",
    "gypsum", "plant protection", "rhizobium",
    "soil", "minikit", "pest", "irrigation",
    "horticulture", "tractor", "power tiller",
    "groundnut", "agriculture"
]

output_file = "data/agriculture_scheme_details.txt"

count = 0

with open(output_file, "w", encoding="utf-8") as file:

    for scheme in schemes:
        name = scheme.get("scheme_name", "")

        if any(word in name.lower() for word in keywords):
            count += 1

            file.write(f"\n{'=' * 70}\n")
            file.write(f"SCHEME {count}: {name}\n")
            file.write(f"Department: {scheme.get('department', 'Not available')}\n")
            file.write(f"Source: {scheme.get('source_url', 'Not available')}\n")

            details = scheme.get("scheme_details", {})

            if isinstance(details, dict):
                for key, value in details.items():
                    file.write(f"\n{key}:\n{value}\n")

            full_text = scheme.get("full_text", "")
            if full_text:
                file.write(f"\nFull Text:\n{full_text}\n")

print(f"Total schemes inspected: {count}")
print(f"Report saved to: {output_file}")
