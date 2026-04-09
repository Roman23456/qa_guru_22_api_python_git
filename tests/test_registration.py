import requests
from faker import Faker
from jsonschema import validate
from shemas.registration_shema import (
    registration_schema,
    registration_schema_error_name,
    registration_schema_error_content_type_text_html,
)

API_URL = "https://book-club.qa.guru/api/v1/users/register/"
fake = Faker()


def test_registration_auth():
    USERNAME = fake.user_name()
    PASSWORD = fake.password(length=10)

    request_body = {"username": USERNAME, "password": PASSWORD}

    response = requests.post(API_URL, json=request_body)

    print("\nStatus code:", response.status_code)
    print(f"Username: {USERNAME}, Password: {PASSWORD}")

    assert response.status_code == 201

    body = response.json()
    validate(body, schema=registration_schema)


def test_registration_error_name_auth():
    PASSWORD = fake.password(length=10)

    request_body = {"password": PASSWORD}

    response = requests.post(API_URL, json=request_body)

    print("\nStatus code:", response.status_code)
    print("Headers:", response.headers)
    print("Body:", response.text)

    assert response.status_code == 400

    body = response.json()
    validate(body, schema=registration_schema_error_name)

    assert body["username"] == ["This field is required."]


def test_registration_error_name_null_auth():
    PASSWORD = fake.password(length=10)

    request_body = {"username": None, "password": PASSWORD}

    response = requests.post(API_URL, json=request_body)

    print("\nStatus code:", response.status_code)
    print("Headers:", response.headers)
    print("Body:", response.text)

    assert response.status_code == 400

    body = response.json()
    validate(body, schema=registration_schema_error_name)

    assert body["username"] == ["This field may not be null."]


def test_error_content_type_text_html_auth():
    USERNAME = fake.user_name()
    PASSWORD = fake.password(length=10)

    request_body = {"username": USERNAME, "password": PASSWORD}
    headers = {"content-type": "text/html"}

    response = requests.post(API_URL, headers=headers, json=request_body)

    print("\nStatus code:", response.status_code)
    print("Headers:", response.headers)
    print("Body:", response.text)

    assert response.status_code == 415

    body = response.json()
    validate(body, schema=registration_schema_error_content_type_text_html)

    assert body["detail"] == 'Unsupported media type "text/html" in request.'
