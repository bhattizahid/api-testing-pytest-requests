import allure
import pytest

from test_data.payloads import build_booking


@allure.feature("Booking - negative cases")
class TestBookingNegative:
    @pytest.mark.negative
    @allure.title("Update without a token is rejected with 403")
    def test_update_without_token(self, client, created_booking):
        booking_id, _ = created_booking

        response = client.update_booking(booking_id, build_booking(), token=None)

        assert response.status_code == 403

    @pytest.mark.negative
    @allure.title("Delete with an invalid token is rejected with 403")
    def test_delete_with_invalid_token(self, client, created_booking):
        booking_id, _ = created_booking

        response = client.delete_booking(booking_id, token="invalid-token")

        assert response.status_code == 403

    @pytest.mark.negative
    @allure.title("Getting a booking that does not exist returns 404")
    def test_get_missing_booking(self, client):
        response = client.get_booking(99999999)

        assert response.status_code == 404

    @pytest.mark.negative
    @pytest.mark.xfail(
        reason="Known defect: API returns 500 instead of 400 when a required field is missing",
        strict=False,
    )
    @allure.title("Creating a booking without a required field returns 400")
    def test_create_booking_missing_firstname(self, client):
        payload = build_booking()
        del payload["firstname"]

        response = client.create_booking(payload)

        assert response.status_code == 400
