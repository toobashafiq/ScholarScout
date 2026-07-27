# =====================================================
# crawler.py
# =====================================================

import requests
from bs4 import BeautifulSoup
from urllib.parse import urljoin

visited = set()


# =====================================================
# CRAWL LINKS
# =====================================================

def crawl_links(url):

    headers = {
        "User-Agent": (
            "Mozilla/5.0 (Windows NT 10.0; Win64; x64) "
            "AppleWebKit/537.36 (KHTML, like Gecko) "
            "Chrome/137.0.0.0 Safari/537.36"
        )
    }

    crawled_links = []

    # Crawl first 10 pages
    pages = [url]

    for i in range(2, 11):
        pages.append(
            urljoin(url, f"page/{i}/")
        )

    for page_url in pages:

        print("=" * 60)
        print("Crawling:", page_url)

        try:

            response = requests.get(
                page_url,
                headers=headers,
                timeout=15
            )

            if response.status_code != 200:
                print("Skipped:", response.status_code)
                continue

            soup = BeautifulSoup(
                response.text,
                "html.parser"
            )

            links = soup.find_all(
                "a",
                href=True
            )

            print("Links Found:", len(links))

            for link in links:

                title = link.get_text(
                    " ",
                    strip=True
                )

                href = link.get("href")

                if not title or not href:
                    continue

                full_link = urljoin(
                    page_url,
                    href
                )

                # Skip duplicate links
                if full_link in visited:
                    continue

                visited.add(full_link)

                # Skip category pages
                if "/category/" in full_link:
                    continue

                # Skip tag pages
                if "/tag/" in full_link:
                    continue

                # Skip search pages
                if "?s=" in full_link:
                    continue

                # Skip anchors
                if "#" in full_link:
                    continue

                lower = title.lower()

                # Ignore menu/navigation links
                skip_words = [

                    "home",
                    "about",
                    "contact",
                    "privacy",
                    "terms",
                    "login",
                    "register",
                    "guidelines",

                    "scholarships in",
                    "bachelor",
                    "master",
                    "phd",

                    "facebook",
                    "twitter",
                    "instagram",
                    "youtube",
                    "telegram",
                    "whatsapp"

                ]

                if any(word in lower for word in skip_words):
                    continue

                keywords = [

                    "scholarship",
                    "fully funded",
                    "fellowship",
                    "internship",
                    "conference",
                    "grant",
                    "program",
                    "summit",
                    "exchange",
                    "festival",
                    "seminar",
                    "training"

                ]

                if not any(word in lower for word in keywords):
                    continue

                print("FOUND:", title)

                crawled_links.append({

                    "title": title,
                    "link": full_link

                })

        except Exception as e:

            print("Crawler Error:", e)

    print("=" * 60)
    print("TOTAL LINKS:", len(crawled_links))

    return crawled_links