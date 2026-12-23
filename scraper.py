
import os
import re
import json
import csv
import time
import requests

from bs4 import BeautifulSoup
from urllib.parse import urljoin, urlparse


# ==================================================
# 1. CONFIGURATION
# ==================================================

BASE_URL = "https://www.tn.gov.in/"

SCHEME_LIST_URL = (
    "https://www.tn.gov.in/scheme_wise.php"
)

DATA_FOLDER = "data"

MAX_SCHEMES = 500

HEADERS = {
    "User-Agent": (
        "Mozilla/5.0 (Windows NT 10.0; Win64; x64) "
        "AppleWebKit/537.36 Chrome/120.0 Safari/537.36"
    )
}

os.makedirs(DATA_FOLDER, exist_ok=True)

session = requests.Session()
session.headers.update(HEADERS)


# ==================================================
# 2. FETCH WEBSITE
# ==================================================

def fetch_page(url):

    try:
        response = session.get(
            url,
            timeout=30
        )

        response.raise_for_status()

        return response.text

    except requests.RequestException as error:

        print(f"Error fetching {url}: {error}")

        return None


# ==================================================
# 3. EXTRACT SCHEME LINKS
# ==================================================

def extract_scheme_links(html):

    soup = BeautifulSoup(html, "html.parser")

    scheme_links = {}

    for anchor in soup.find_all("a", href=True):

        href = anchor["href"].strip()

        scheme_name = anchor.get_text(
            " ",
            strip=True
        )

        full_url = urljoin(
            SCHEME_LIST_URL,
            href
        )

        parsed_url = urlparse(full_url)

        # Accept only official scheme detail pages
        if (
            parsed_url.netloc == "www.tn.gov.in"
            and parsed_url.path.endswith("/scheme_details.php")
        ):

            if not scheme_name:
                scheme_name = "Scheme"

            scheme_links[full_url] = scheme_name

    return scheme_links


# ==================================================
# 4. EXTRACT SCHEME DETAILS
# ==================================================

def extract_scheme_details(url, scheme_name):

    html = fetch_page(url)

    if not html:
        return None

    soup = BeautifulSoup(html, "html.parser")

    details = {
        "scheme_name": scheme_name,
        "department": "",
        "scheme_details": {},
        "description": "",
        "source_url": url
    }

    # Extract table information
    for row in soup.find_all("tr"):

        cells = row.find_all(["td", "th"])

        if len(cells) < 2:
            continue

        label = cells[0].get_text(
            " ",
            strip=True
        ).strip(" :")

        value = " ".join(
            cell.get_text(" ", strip=True)
            for cell in cells[1:]
        ).strip()

        if label and value:

            details["scheme_details"][label] = value

            if label.lower() == "scheme title/name":
                details["scheme_name"] = value

            if label.lower() == "concerned department":
                details["department"] = value

            if label.lower() == "description":
                details["description"] = value

    # Extract page text as additional context
    page_text = soup.get_text(
        separator="\n",
        strip=True
    )

    details["full_text"] = page_text

    return details


# ==================================================
# 5. SAVE SCHEME DATA
# ==================================================

def save_scheme_data(schemes):

    # Save JSON
    json_path = os.path.join(
        DATA_FOLDER,
        "schemes.json"
    )

    with open(
        json_path,
        "w",
        encoding="utf-8"
    ) as file:

        json.dump(
            schemes,
            file,
            indent=4,
            ensure_ascii=False
        )

    # Save combined text
    text_path = os.path.join(
        DATA_FOLDER,
        "schemes.txt"
    )

    with open(
        text_path,
        "w",
        encoding="utf-8"
    ) as file:

        for scheme in schemes:

            file.write("\n" + "=" * 80 + "\n")

            file.write(
                f"SCHEME: {scheme['scheme_name']}\n"
            )

            file.write(
                f"DEPARTMENT: {scheme['department']}\n"
            )

            file.write(
                f"SOURCE: {scheme['source_url']}\n"
            )

            file.write("\nSCHEME INFORMATION:\n")

            for key, value in scheme["scheme_details"].items():

                file.write(f"{key}: {value}\n")

            file.write("\nFULL PAGE CONTENT:\n")

            file.write(scheme["full_text"])

            file.write("\n")

    # Save CSV summary
    csv_path = os.path.join(
        DATA_FOLDER,
        "scheme_links.csv"
    )

    with open(
        csv_path,
        "w",
        newline="",
        encoding="utf-8-sig"
    ) as file:

        writer = csv.DictWriter(
            file,
            fieldnames=[
                "scheme_name",
                "department",
                "source_url"
            ]
        )

        writer.writeheader()

        for scheme in schemes:

            writer.writerow({
                "scheme_name": scheme["scheme_name"],
                "department": scheme["department"],
                "source_url": scheme["source_url"]
            })

    print("\nAll scheme data saved successfully!")


# ==================================================
# 6. MAIN EXECUTION
# ==================================================

def main():

    print("=" * 60)
    print("TAMIL NADU GOVERNMENT SCHEME SCRAPER")
    print("=" * 60)

    print("\nStep 1: Fetching A-Z scheme listing...")

    html = fetch_page(SCHEME_LIST_URL)

    if not html:

        print("Unable to access scheme listing.")
        return

    # Save listing HTML for debugging
    with open(
        os.path.join(DATA_FOLDER, "scheme_listing.html"),
        "w",
        encoding="utf-8"
    ) as file:

        file.write(html)

    print("Scheme listing downloaded.")

    print("\nStep 2: Extracting individual scheme URLs...")

    scheme_links = extract_scheme_links(html)

    print("Total scheme detail links found:", len(scheme_links))

    if not scheme_links:

        print("\nNo scheme detail links were found.")

        print(
            "Please inspect data/scheme_listing.html "
            "to identify the page structure."
        )

        return

    # Limit crawling to configured maximum
    selected_links = list(scheme_links.items())[:MAX_SCHEMES]

    print("\nStep 3: Downloading individual scheme pages...")

    all_schemes = []

    for index, (url, name) in enumerate(
        selected_links,
        start=1
    ):

        print(
            f"\n[{index}/{len(selected_links)}] "
            f"Extracting: {name}"
        )

        scheme = extract_scheme_details(
            url,
            name
        )

        if scheme:

            all_schemes.append(scheme)

            print("Successfully extracted!")

        else:

            print("Could not extract this scheme.")

        # Avoid sending requests too quickly
        time.sleep(0.5)

    print("\nStep 4: Saving extracted information...")

    save_scheme_data(all_schemes)

    print("\n" + "=" * 60)
    print("SCRAPING COMPLETED")
    print("=" * 60)

    print("Total links found:", len(scheme_links))
    print("Successfully extracted:", len(all_schemes))
    print("Failed:", len(selected_links) - len(all_schemes))

    print("\nGenerated files:")
    print("1. data/schemes.json")
    print("2. data/schemes.txt")
    print("3. data/scheme_links.csv")
    print("4. data/scheme_listing.html")


if __name__ == "__main__":

    main()
