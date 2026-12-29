import pytest

from api.booking_client import BookingClient
from test_data.payloads import ADMIN_PASSWORD, ADMIN_USERNAME, build_booking


@pytest.fixture(scope="session")
def client() -> BookingClient:
    return BookingClient()


@pytest.fixture(scope="session")
def token(client: BookingClient) -> str:
    response = client.create_token(ADMIN_USERNAME, ADMIN_PASSWORD)
    assert response.status_code == 200, response.text
    return response.json()["token"]


@pytest.fixture
def created_booking(client: BookingClient, token: str):
    """Create a booking for the test, then delete it afterwards."""
    payload = build_booking()
    response = client.create_booking(payload)
    assert response.status_code == 200, response.text
    booking_id = response.json()["bookingid"]

    yield booking_id, payload

    client.delete_booking(booking_id, token)
