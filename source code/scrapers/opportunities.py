# =====================================================
# opportunities.py
# =====================================================
import re
import requests
from bs4 import BeautifulSoup
from scrapers.crawler import crawl_links


def scrape_opportunities(url):

    scholarships = []

    try:

        # Get all scholarship links from crawler
        links = crawl_links(url)

        print("Crawler Found:", len(links))

        visited = set()

        for item in links:

            title = item["title"]
            full_link = item["link"]

            if full_link in visited:
                continue

            visited.add(full_link)

            # Detect country
            country = get_country(title)

            # If not found in title, scrape page
            if country == "Unknown":
                country = scrape_country(full_link)
            if country == "Unknown":
                continue

            print("FOUND:", title)

            scholarships.append({

                "Scholarship": title,
                "Country": country,
                "Deadline": "Not Loaded",
                "Eligibility": "Not Loaded",
                "Link": full_link

            })

    except Exception as e:

        print("Opportunities Error:", e)

    print("TOTAL Opportunities:", len(scholarships))

    return scholarships


# =====================================================
# COUNTRY DETECTION
# =====================================================

def get_country(title):

    countries = [

        "USA",
        "Canada",
        "UK",
        "Australia",
        "Germany",
        "China",
        "Japan",
        "South Korea",
        "Thailand",
        "Singapore",
        "France",
        "Italy",
        "Netherlands",
        "Switzerland",
        "Belgium",
        "Austria",
        "Turkey",
        "Malaysia",
        "Indonesia",
        "Brunei",
        "Russia",
        "Taiwan",
        "Brazil",
        "Hong Kong",
        "South Africa",
        "Norway",
        "Mongolia",
        "Azerbaijan",
        "New Zealand",
        "Mexico",
        "Europe"

    ]

    title = title.lower()

    for country in countries:

        if country.lower() in title:
            return country

    return "Unknown"

# =====================================================
# SCRAPE COUNTRY FROM PAGE
# =====================================================

def scrape_country(url):

    countries = [

        "USA",
        "United States",
        "Canada",
        "UK",
        "United Kingdom",
        "Australia",
        "Germany",
        "China",
        "Japan",
        "South Korea",
        "Thailand",
        "Singapore",
        "France",
        "Italy",
        "Netherlands",
        "Switzerland",
        "Belgium",
        "Austria",
        "Turkey",
        "Malaysia",
        "Indonesia",
        "Brunei",
        "Russia",
        "Taiwan",
        "Brazil",
        "Hong Kong",
        "South Africa",
        "Norway",
        "Mongolia",
        "Azerbaijan",
        "New Zealand",
        "Mexico",
        "Europe"

    ]

    headers = {
        "User-Agent": (
            "Mozilla/5.0 (Windows NT 10.0; Win64; x64) "
            "AppleWebKit/537.36 (KHTML, like Gecko) "
            "Chrome/125.0 Safari/537.36"
        )
    }

    try:

        response = requests.get(url, headers=headers, timeout=15)
        response.raise_for_status()

        soup = BeautifulSoup(response.text, "html.parser")

        text = soup.get_text(" ", strip=True).lower()

        # Look for any country name in page text
        for country in countries:
            if country.lower() in text:
                if country == "United States":
                    return "USA"
                elif country == "United Kingdom":
                    return "UK"
                else:
                    return country

        # Extra pattern: "Study in Germany", "Country: Canada"
        patterns = [
            r"study in\s+([a-zA-Z\s]+)",
            r"country\s*[:\-]\s*([a-zA-Z\s]+)",
            r"host country\s*[:\-]?\s*([a-zA-Z\s]+)"
        ]

        for pattern in patterns:
            match = re.search(pattern, text)
            if match:
                value = match.group(1).strip().title()

                for country in countries:
                    if country.lower() == value.lower():
                        if country == "United States":
                            return "USA"
                        elif country == "United Kingdom":
                            return "UK"
                        else:
                            return country

    except Exception:
        pass

    return "Unknown"