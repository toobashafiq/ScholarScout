# =====================================================
# parser.py
# =====================================================


def clean_data(data):

    cleaned = []

    seen = set()


    for item in data:


        name = item.get(
            "Scholarship",
            ""
        ).strip()



        # Skip empty names

        if not name:
            continue




        country = item.get(
            "Country",
            "Unknown"
        ).strip()



        # Remove duplicate scholarships

        if name.lower() in seen:

            continue



        seen.add(
            name.lower()
        )



        cleaned.append({


            "Scholarship": name,



            "Country": country,



            "Deadline": item.get(
                "Deadline",
                "Not Available"
            ).strip(),



            "Eligibility": item.get(
                "Eligibility",
                "Not Available"
            ).strip(),



            "Link": item.get(
                "Link",
                ""
            ).strip()


        })



    return cleaned