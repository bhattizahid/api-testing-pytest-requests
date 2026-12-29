import allure
import pytest
from jsonschema import validate

from schemas.booking_schemas import TOKEN_SCHEMA
from test_data.payloads import ADMIN_PASSWORD, ADMIN_USERNAME


@allure.feature("Health check")
@pytest.mark.smoke
def test_ping_returns_201(client):
    response = client.ping()

    assert response.status_code == 201


@allure.feature("Auth")
class TestAuth:
    @pytest.mark.smoke
    @allure.title("Valid admin login returns a token")
    def test_valid_credentials_return_token(self, client):
        response = client.create_token(ADMIN_USERNAME, ADMIN_PASSWORD)

        assert response.status_code == 200
        validate(response.json(), TOKEN_SCHEMA)

    @pytest.mark.negative
    @allure.title("Wrong password returns 'Bad credentials' and no token")
    def test_wrong_password_returns_no_token(self, client):
        response = client.create_token(ADMIN_USERNAME, "wrong-password")

        assert response.status_code == 200  # this API returns 200 even for a failed login
        body = response.json()
        assert body.get("reason") == "Bad credentials"
        assert "token" not in body

    @pytest.mark.smoke
    @allure.title("Response time for login is under 3 seconds")
    def test_auth_response_time(self, client):
        response = client.create_token(ADMIN_USERNAME, ADMIN_PASSWORD)

        assert response.elapsed.total_seconds() < 3
