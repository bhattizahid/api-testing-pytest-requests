# API Testing with pytest, Requests & Postman

![API Tests](https://github.com/bhattizahid/api-testing-pytest-requests/actions/workflows/api-tests.yml/badge.svg)
![Python](https://img.shields.io/badge/Python-3.10%2B-3776AB?logo=python&logoColor=white)
![pytest](https://img.shields.io/badge/pytest-0A9EDC?logo=pytest&logoColor=white)
![Postman](https://img.shields.io/badge/Postman-FF6C37?logo=postman&logoColor=white)

REST API tests for the [Restful Booker](https://restful-booker.herokuapp.com/apidoc/index.html) practice API, written two ways:

1. **Python** — pytest, Requests, and JSON Schema validation
2. **Postman** — a collection with test scripts, run in CI by **Newman**

> Restful Booker is a public API made for practising API testing. It has some bugs on purpose. The admin login used here is the documented demo account.

## What It Tests

| Area | Checks |
| --- | --- |
| Health | `/ping` returns 201 |
| Auth | Valid login returns a token, wrong password returns no token, response time |
| Create & read | Create a booking, read it back, compare every field, check the JSON schema |
| Search | Booking list, filter by first and last name |
| Update | Full update (PUT), partial update (PATCH) |
| Delete | Delete a booking, then confirm it returns 404 |
| Security | Update without a token (403), delete with an invalid token (403) |
| Negative | Missing booking (404), missing required field (known defect, marked `xfail`) |

## Key Features

- **API client class** — every HTTP call lives in `api/booking_client.py`, so tests only describe behaviour
- **JSON Schema validation** — checks the shape and data types of every response
- **Fixtures with cleanup** — each test creates its own booking and deletes it afterwards
- **Test data builder** — `build_booking()` makes unique, valid data for every test
- **Known defects tracked** — the missing-field bug is marked `xfail` with the reason, instead of being hidden
- **Reports** — Allure (with request and response bodies) and a single-file HTML report
- **CI/CD** — GitHub Actions runs the pytest suite and the Postman collection in parallel

## Project Structure

```
api-testing-pytest-requests/
├── .github/workflows/api-tests.yml    # CI: pytest + Newman
├── api/booking_client.py               # API client
├── schemas/booking_schemas.py          # JSON schemas
├── test_data/payloads.py               # Test data builder
├── tests/
│   ├── test_health_and_auth.py
│   ├── test_booking_crud.py
│   └── test_booking_negative.py
├── postman/
│   ├── Restful-Booker.postman_collection.json
│   └── Restful-Booker.postman_environment.json
├── conftest.py                         # Fixtures
└── pytest.ini
```

## How to Run

**Python tests**

```bash
git clone https://github.com/bhattizahid/api-testing-pytest-requests.git
cd api-testing-pytest-requests
python -m venv .venv
# Windows: .venv\Scripts\activate   |   macOS/Linux: source .venv/bin/activate
pip install -r requirements.txt

pytest                 # all tests
pytest -m smoke        # smoke tests only
pytest -m negative     # negative tests only
```

The HTML report is saved to `reports/report.html`. For Allure: `allure serve allure-results`.

**Postman tests**

- **In Postman:** import both files from the `postman/` folder, choose the "Restful Booker" environment, and run the collection.
- **From the command line:**

```bash
npm install -g newman
newman run postman/Restful-Booker.postman_collection.json -e postman/Restful-Booker.postman_environment.json
```

## Author

**Zahid Nawaz** — Senior Software Quality Assurance Engineer
[LinkedIn](https://linkedin.com/in/forzahid1)
