"""Synthetic records. NOT real data: generated randomly for demonstration only.

The field names mirror the public survey tables in ../../data so the demo can be
read next to them, but no real response is used here.
"""

import random

TENURE = ["<2 years", "2-5 years", "5-15 years", ">15 years"]
TENURE_WEIGHTS = [24, 22, 39, 14]

FIRST_CONTACT = ["women_family_station", "emergency_911", "security_station", "family_friends"]
FIRST_CONTACT_WEIGHTS = [38, 37, 11, 10]


def make_records(n, seed):
    rng = random.Random(seed)
    return [
        {
            "tenure_band": rng.choices(TENURE, TENURE_WEIGHTS)[0],
            "first_contact_route": rng.choices(FIRST_CONTACT, FIRST_CONTACT_WEIGHTS)[0],
        }
        for _ in range(n)
    ]
