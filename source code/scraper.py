# =====================================================
# scraper.py
# =====================================================

from scrapers.opportunities import scrape_opportunities




# =====================================================
# FETCH SCHOLARSHIPS
# =====================================================

def fetch_scholarships(url):

    try:

        print("\nScraping:", url)



        # ==========================================
        # Opportunities Corners
        # ==========================================

        if "opportunitiescorners.com" in url:

            return scrape_opportunities(url)

        # ==========================================
        # Unknown Website
        # ==========================================

        else:

            print(
                "Unsupported Website:",
                url
            )

            return []



    except Exception as e:

        print(
            "Scraper Error:",
            e
        )

        return []