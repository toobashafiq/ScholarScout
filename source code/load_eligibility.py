import requests
from bs4 import BeautifulSoup
import re


def load_eligibility(link):

    headers = {
        "User-Agent": (
            "Mozilla/5.0 (Windows NT 10.0; Win64; x64) "
            "AppleWebKit/537.36 (KHTML, like Gecko) "
            "Chrome/126.0 Safari/537.36"
        )
    }

    keywords = [
        "eligibility",
        "eligibility criteria",
        "eligible",
        "requirements",
        "who can apply",
        "qualification",
        "criteria",
        "admission requirements",
        "entry requirements"
    ]

    try:

        response = requests.get(
            link,
            headers=headers,
            timeout=10
        )

        response.raise_for_status()

        def clean_text(text):
            text = re.sub(r"\s+", " ", text)
            text = text.replace("|", " • ")
            return text.strip()

        soup = BeautifulSoup(response.text, "html.parser")

        # Remove unwanted tags
        for tag in soup(["script", "style", "noscript", "header", "footer", "nav", "aside"]):
            tag.decompose()

        # -----------------------------
        # Method 1: Find heading
        # -----------------------------
        headings = soup.find_all(["h1", "h2", "h3", "h4", "h5", "h6"])

        for heading in headings:

            heading_text = heading.get_text(" ", strip=True).lower()

            if any(word in heading_text for word in keywords):

                result = []

                sibling = heading.find_next_sibling()

                while sibling:

                    if sibling.name in ["h1", "h2", "h3", "h4", "h5", "h6"]:
                        break

                    if sibling.name in ["ul", "ol"]:

                        for li in sibling.find_all("li", recursive=False):

                            txt = clean_text(li.get_text(" ", strip=True))

                            if 10 < len(txt) < 200:
                                result.append(txt)

                    elif sibling.name == "p":

                        txt = clean_text(sibling.get_text(" ", strip=True))

                        if 20 < len(txt) < 250:
                            result.append(txt)

                    sibling = sibling.find_next_sibling()

                result = list(dict.fromkeys(result))

                if result:
                    return " • ".join(result[:5])

        # -----------------------------
        # Method 2: Search in paragraphs
        # -----------------------------
        paragraphs = soup.find_all(["p", "div"])

        for p in paragraphs:

            txt = p.get_text(
                " ",
                strip=True
            )

            lower = txt.lower()

            if any(word in lower for word in keywords):

                if 30 < len(txt) < 250:
                    return clean_text(txt)

        # -----------------------------
        # Method 3: Fallback
        # -----------------------------
        text = soup.get_text(
            "\n",
            strip=True
        )

        lines = [
            line.strip()
            for line in text.split("\n")
            if line.strip()
        ]

        for i, line in enumerate(lines):

            if any(word in line.lower() for word in keywords):

                result = []

                for j in range(
                    i + 1,
                    min(i + 15, len(lines))
                ):

                    current = lines[j]

                    if any(
                        word in current.lower()
                        for word in keywords
                    ):
                        continue

                    result.append(current)

                if result:
                    return clean_text(" • ".join(result[:5]))

        return "Not Available"

    except Exception as e:

        print("Eligibility Error:", e)
        return "Not Available"