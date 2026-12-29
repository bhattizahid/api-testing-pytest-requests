"""Test data builders.

Restful Booker is a public practice API. The admin login below is the
documented demo account, not a real credential.
"""

import os
import random
import uuid
from datetime import date, timedelta

ADMIN_USERNAME = os.getenv("API_USERNAME", "admin")
ADMIN_PASSWORD = os.getenv("API_PASSWORD", "password123")


def build_booking(**overrides) -> dict:
    """Return a valid booking. Pass keyword arguments to change any field."""
    check_in = date.today() + timedelta(days=random.randint(1, 30))
    booking = {
        "firstname": "QA",
        "lastname": f"Test-{uuid.uuid4().hex[:6]}",
        "totalprice": random.randint(50, 500),
        "depositpaid": True,
        "bookingdates": {
            "checkin": check_in.isoformat(),
            "checkout": (check_in + timedelta(days=3)).isoformat(),
        },
        "additionalneeds": "Breakfast",
    }
    booking.update(overrides)
    return booking
