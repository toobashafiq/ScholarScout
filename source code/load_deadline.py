import requests
from bs4 import BeautifulSoup
import re


def load_deadline(link):

    headers = {
        "User-Agent": "Mozilla/5.0"
    }

    try:

        response = requests.get(
            link,
            headers=headers,
            timeout=10
        )

        soup = BeautifulSoup(
            response.text,
            "html.parser"
        )

        text = soup.get_text(" ", strip=True)


        patterns = [

            r"Deadline\s*[:\-]?\s*(\d{1,2}(?:st|nd|rd|th)?\s+\w+\s+\d{4})",

            r"Deadline\s*[:\-]?\s*(\d{1,2}\s+\w+\s+\d{4})",

            r"Deadline\s*[:\-]?\s*(\w+\s+\d{1,2},\s+\d{4})"

        ]


        for pattern in patterns:

            match = re.search(
                pattern,
                text,
                re.IGNORECASE
            )

            if match:
                return match.group(1)


        return "Not Available"


    except Exception as e:

        print("Deadline Error:", e)

        return "Not Available"