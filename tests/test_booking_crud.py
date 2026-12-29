import allure
import pytest
from jsonschema import validate

from schemas.booking_schemas import BOOKING_ID_LIST_SCHEMA, BOOKING_SCHEMA, CREATE_BOOKING_SCHEMA
from test_data.payloads import build_booking


@allure.feature("Booking CRUD")
class TestBookingCrud:
    @pytest.mark.smoke
    @allure.title("Create a booking and get it back with the same data")
    def test_create_and_get_booking(self, client, token):
        payload = build_booking()

        create_response = client.create_booking(payload)
        assert create_response.status_code == 200
        validate(create_response.json(), CREATE_BOOKING_SCHEMA)
        booking_id = create_response.json()["bookingid"]

        get_response = client.get_booking(booking_id)
        assert get_response.status_code == 200
        validate(get_response.json(), BOOKING_SCHEMA)
        assert get_response.json() == payload

        client.delete_booking(booking_id, token)

    @pytest.mark.regression
    @allure.title("Booking list returns booking IDs")
    def test_get_booking_ids(self, client):
        response = client.get_booking_ids()

        assert response.status_code == 200
        validate(response.json(), BOOKING_ID_LIST_SCHEMA)
        assert len(response.json()) > 0

    @pytest.mark.regression
    @allure.title("Filter bookings by first and last name")
    def test_filter_by_name(self, client, created_booking):
        booking_id, payload = created_booking

        response = client.get_booking_ids(
            firstname=payload["firstname"], lastname=payload["lastname"]
        )

        assert response.status_code == 200
        assert booking_id in [item["bookingid"] for item in response.json()]

    @pytest.mark.regression
    @allure.title("Full update (PUT) replaces every field")
    def test_full_update(self, client, token, created_booking):
        booking_id, _ = created_booking
        new_data = build_booking(firstname="Updated", totalprice=999, depositpaid=False)

        response = client.update_booking(booking_id, new_data, token)

        assert response.status_code == 200
        assert response.json() == new_data

    @pytest.mark.regression
    @allure.title("Partial update (PATCH) changes only the sent fields")
    def test_partial_update(self, client, token, created_booking):
        booking_id, original = created_booking

        response = client.partial_update_booking(
            booking_id, {"additionalneeds": "Late checkout"}, token
        )

        assert response.status_code == 200
        body = response.json()
        assert body["additionalneeds"] == "Late checkout"
        assert body["firstname"] == original["firstname"]
        assert body["totalprice"] == original["totalprice"]

    @pytest.mark.regression
    @allure.title("Deleted booking can no longer be found")
    def test_delete_booking(self, client, token):
        booking_id = client.create_booking(build_booking()).json()["bookingid"]

        delete_response = client.delete_booking(booking_id, token)
        assert delete_response.status_code == 201

        get_response = client.get_booking(booking_id)
        assert get_response.status_code == 404
