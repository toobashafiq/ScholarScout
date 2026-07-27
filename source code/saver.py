# =====================================================
# saver.py
# =====================================================

import pandas as pd


def save_to_csv(data, filename):

    df = pd.DataFrame(data)

    df.to_csv(
        filename,
        index=False
    )


def load_csv(filename):

    try:

        df = pd.read_csv(filename)

    except Exception:

        df = pd.DataFrame(columns=[
            "Scholarship",
            "Country",
            "Deadline",
            "Eligibility",
            "Link"
        ])

    return df