"""A small client for the Restful Booker API.

Keeping every HTTP call in one class means tests only describe behaviour,
and a change to the API is fixed in one place.
"""

import os

import allure
import requests

BASE_URL = os.getenv("BASE_URL", "https://restful-booker.herokuapp.com")
TIMEOUT_SECONDS = 15


class BookingClient:
    def __init__(self, base_url: str = BASE_URL) -> None:
        self.base_url = base_url.rstrip("/")
        self.session = requests.Session()
        self.session.headers.update(
            {"Content-Type": "application/json", "Accept": "application/json"}
        )

    def _request(self, method: str, path: str, **kwargs) -> requests.Response:
        url = f"{self.base_url}{path}"
        with allure.step(f"{method} {path}"):
            response = self.session.request(method, url, timeout=TIMEOUT_SECONDS, **kwargs)
            allure.attach(
                response.text or "(empty body)",
                name=f"Response {response.status_code}",
                attachment_type=allure.attachment_type.TEXT,
            )
        return response

    # Health
    def ping(self) -> requests.Response:
        return self._request("GET", "/ping")

    # Auth
    def create_token(self, username: str, password: str) -> requests.Response:
        return self._request("POST", "/auth", json={"username": username, "password": password})

    # Bookings
    def get_booking_ids(self, **filters) -> requests.Response:
        return self._request("GET", "/booking", params=filters)

    def get_booking(self, booking_id: int) -> requests.Response:
        return self._request("GET", f"/booking/{booking_id}")

    def create_booking(self, payload: dict) -> requests.Response:
        return self._request("POST", "/booking", json=payload)

    def update_booking(self, booking_id: int, payload: dict, token: str | None) -> requests.Response:
        return self._request("PUT", f"/booking/{booking_id}", json=payload, headers=self._auth(token))

    def partial_update_booking(
        self, booking_id: int, payload: dict, token: str | None
    ) -> requests.Response:
        return self._request(
            "PATCH", f"/booking/{booking_id}", json=payload, headers=self._auth(token)
        )

    def delete_booking(self, booking_id: int, token: str | None) -> requests.Response:
        return self._request("DELETE", f"/booking/{booking_id}", headers=self._auth(token))

    @staticmethod
    def _auth(token: str | None) -> dict:
        return {"Cookie": f"token={token}"} if token else {}
