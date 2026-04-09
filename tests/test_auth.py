import requests
from jsonschema import validate
from shemas.auth_schema import (
    success_auth,
    wrong_credentials_auth,
    unsupported_media_type,
    missing_field_error_schema_user,
    missing_field_error_schema_password,
    null_password_error_schema,
    null_user_error_schema,
    true_password_error_schema,
    true_username_error_schema,
)

API_URL = "https://book-club.qa.guru/api/v1/auth/token/"
USERNAME = "Roman"
PASSWORD = "1234"
TOKEN_PATH = "eyJhbGciOiJIUzI1NiIsInR5cCI6IkpXVCJ9.eyJ0b2tlbl90eXBl"


def test_successful_auth():
    request_body = {"username": USERNAME, "password": PASSWORD}

    response = requests.post(API_URL, json=request_body)

    print("\nStatus code:", response.status_code)
    print("Headers:", response.headers)
    print("Body:", response.text)

    assert response.status_code == 200

    body = response.json()
    validate(body, schema=success_auth)

    access_token = body["access"]
    refresh_token = body["refresh"]
    assert TOKEN_PATH in access_token
    assert TOKEN_PATH in refresh_token
    assert len(access_token.split(".")) == 3
    assert len(refresh_token.split(".")) == 3
    assert access_token != refresh_token


def test_wrong_credentials_password_auth():
    request_body = {"username": USERNAME, "password": "wrong"}  # неправильный пароль

    response = requests.post(API_URL, json=request_body)

    print("\nStatus code:", response.status_code)
    print("Headers:", response.headers)
    print("Body:", response.text)

    assert response.status_code == 401

    body = response.json()
    validate(body, schema=wrong_credentials_auth)

    assert body["detail"] == "Invalid username or password."


def test_wrong_credentials_user_auth():
    request_body = {"username": "wrong", "password": PASSWORD}  # неправильный логин
    response = requests.post(API_URL, json=request_body)

    print("\nStatus code:", response.status_code)
    print("Headers:", response.headers)
    print("Body:", response.text)

    assert response.status_code == 401

    body = response.json()
    validate(body, schema=wrong_credentials_auth)

    assert body["detail"] == "Invalid username or password."


def test_missing_password_auth():
    request_body = {"username": USERNAME}

    response = requests.post(API_URL, json=request_body)

    print("\nStatus code:", response.status_code)
    print("Headers:", response.headers)
    print("Body:", response.text)

    assert response.status_code == 400

    body = response.json()
    validate(body, schema=missing_field_error_schema_password)

    assert body["password"] == ["This field is required."]


def test_missing_user_auth():
    request_body = {"password": PASSWORD}

    response = requests.post(API_URL, json=request_body)

    print("\nStatus code:", response.status_code)
    print("Headers:", response.headers)
    print("Body:", response.text)

    assert response.status_code == 400

    body = response.json()
    validate(body, schema=missing_field_error_schema_user)

    assert body["username"] == ["This field is required."]


def test_missing_null_user_auth():
    request_body = {"username": None, "password": PASSWORD}

    response = requests.post(API_URL, json=request_body)

    print("\nStatus code:", response.status_code)
    print("Headers:", response.headers)
    print("Body:", response.text)

    assert response.status_code == 400

    body = response.json()
    validate(body, schema=null_user_error_schema)

    assert body["username"] == ["This field may not be null."]


def test_missing_null_password_auth():
    request_body = {"username": USERNAME, "password": None}

    response = requests.post(API_URL, json=request_body)

    print("\nStatus code:", response.status_code)
    print("Headers:", response.headers)
    print("Body:", response.text)

    assert response.status_code == 400

    body = response.json()
    validate(body, schema=null_password_error_schema)

    assert body["password"] == ["This field may not be null."]


def test_missing_true_password_auth():
    request_body = {"username": USERNAME, "password": True}

    response = requests.post(API_URL, json=request_body)

    print("\nStatus code:", response.status_code)
    print("Headers:", response.headers)
    print("Body:", response.text)

    assert response.status_code == 400

    body = response.json()
    validate(body, schema=true_password_error_schema)

    assert body["password"] == ["Not a valid string."]


def test_missing_true_username_auth():
    request_body = {"username": True, "password": PASSWORD}

    response = requests.post(API_URL, json=request_body)

    print("\nStatus code:", response.status_code)
    print("Headers:", response.headers)
    print("Body:", response.text)

    assert response.status_code == 400

    body = response.json()
    validate(body, schema=true_username_error_schema)

    assert body["username"] == ["Not a valid string."]


def test_wrong_content_type_auth():
    request_body = {"username": USERNAME, "password": PASSWORD}
    headers = {"content-type": "image/png"}

    response = requests.post(API_URL, headers=headers, json=request_body)

    print("\nStatus code:", response.status_code)
    print("Headers:", response.headers)
    print("Body:", response.text)

    assert response.status_code == 415

    body = response.json()
    validate(body, schema=unsupported_media_type)

    assert body["detail"] == 'Unsupported media type "image/png" in request.'


def test_wrong_accept_type_auth():
    request_body = {"username": USERNAME, "password": PASSWORD}
    headers = {"accept": "application/xml"}

    response = requests.post(API_URL, headers=headers, json=request_body)

    print("\nStatus code:", response.status_code)
    print("Headers:", response.headers)
    print("Body:", response.text)

    assert response.status_code == 406

    body = response.json()
    validate(body, schema=unsupported_media_type)

    assert body["detail"] == "Could not satisfy the request Accept header."


def test_wrong_content_type_text_html_auth():
    request_body = {"username": USERNAME, "password": PASSWORD}
    headers = {"content-type": "text/html"}

    response = requests.post(API_URL, headers=headers, json=request_body)

    print("\nStatus code:", response.status_code)
    print("Headers:", response.headers)
    print("Body:", response.text)

    assert response.status_code == 415

    body = response.json()
    validate(body, schema=unsupported_media_type)

    assert body["detail"] == 'Unsupported media type "text/html" in request.'
