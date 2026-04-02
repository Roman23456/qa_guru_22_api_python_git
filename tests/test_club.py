import requests
import random
from jsonschema import validate

from shemas.club_shema import success_create_club, error_club_null

API_URL = "https://book-club.qa.guru/api/v1"
USERNAME = "Roman"
PASSWORD = "1234"
USERNAME_ID = 871


def test_success_create_club():
    auth_body = {"username": USERNAME, "password": PASSWORD}
    auth_response = requests.post(API_URL + "/auth/token/", json=auth_body)
    access_token = auth_response.json()["access"]

    book_title = f"Some another book {random.randint(1000, 999999)}"
    book_author = f"Some author"
    club_body = {
        "bookTitle": book_title,
        "bookAuthors": book_author,
        "publicationYear": 2147483647,
        "description": "Hello world",
        "telegramChatLink": "https://t.me/qa.guru"
    }
    club_headers = {"Authorization": "Bearer " + access_token}
    club_response = requests.post(API_URL + "/clubs/", headers=club_headers, json=club_body)

    print("\nStatus code:", club_response.status_code)
    print("Headers:", club_response.headers)
    print("Body:", club_response.text)

    assert club_response.status_code == 201

    club_response_body = club_response.json()
    validate(club_response_body, schema=success_create_club)

    assert club_response_body["bookTitle"] == book_title
    assert club_response_body["bookAuthors"] == book_author
    assert club_response_body["publicationYear"] == 2147483647
    assert club_response_body["description"] == "Hello world"
    assert club_response_body["telegramChatLink"] == "https://t.me/qa.guru"
    assert club_response_body["owner"] == USERNAME_ID
    assert USERNAME_ID in club_response_body["members"]
    assert len(club_response_body["reviews"]) == 0
    assert club_response_body["modified"] is None

    # Удаляем клуб
    club_id = club_response_body["id"]
    delete_response = requests.delete(API_URL + f"/clubs/{club_id}/", headers=club_headers)
    assert delete_response.status_code is 204
    print('Клуб удален')


def test_error_null_test():
    auth_body = {"username": USERNAME, "password": PASSWORD}
    auth_response = requests.post(API_URL + "/auth/token/", json=auth_body)
    access_token = auth_response.json()["access"]

    book_author = f"Some author"
    club_body = {
        "bookTitle": None,
        "bookAuthors": book_author,
        "publicationYear": 2147483647,
        "description": "Hello world",
        "telegramChatLink": "https://t.me/qa.guru"
    }
    club_headers = {"Authorization": "Bearer " + access_token}
    club_response = requests.post(API_URL + "/clubs/", headers=club_headers, json=club_body)

    print("\nStatus code:", club_response.status_code)
    print("Headers:", club_response.headers)
    print("Body:", club_response.text)

    club_response_body = club_response.json()
    validate(club_response_body, schema=error_club_null)

    assert club_response.status_code == 400
    assert club_response_body["bookTitle"] == ["This field may not be null."]


def test_error_false_test():
    auth_body = {"username": USERNAME, "password": PASSWORD}
    auth_response = requests.post(API_URL + "/auth/token/", json=auth_body)
    access_token = auth_response.json()["access"]

    book_author = f"Some author"
    club_body = {
        "bookTitle": False,
        "bookAuthors": book_author,
        "publicationYear": 2147483647,
        "description": "Hello world",
        "telegramChatLink": "https://t.me/qa.guru"
    }
    club_headers = {"Authorization": "Bearer " + access_token}
    club_response = requests.post(API_URL + "/clubs/", headers=club_headers, json=club_body)

    print("\nStatus code:", club_response.status_code)
    print("Headers:", club_response.headers)
    print("Body:", club_response.text)

    club_response_body = club_response.json()
    validate(club_response_body, schema=error_club_null)

    assert club_response.status_code == 400
    assert club_response_body["bookTitle"] == ["Not a valid string."]


def test_error_true_test():
    auth_body = {"username": USERNAME, "password": PASSWORD}
    auth_response = requests.post(API_URL + "/auth/token/", json=auth_body)
    access_token = auth_response.json()["access"]

    club_body = {
        "bookTitle": True,
        "bookAuthors": "Hello world",
        "publicationYear": 2147483647,
        "description": "Some descr",
        "telegramChatLink": "https://t.me/qa.guru"
    }
    club_headers = {"Authorization": "Bearer " + access_token}
    club_response = requests.post(API_URL + "/clubs/", headers=club_headers, json=club_body)

    print("\nStatus code:", club_response.status_code)
    print("Headers:", club_response.headers)
    print("Body:", club_response.text)

    club_response_body = club_response.json()
    validate(club_response_body, schema=error_club_null)

    assert club_response.status_code == 400
    assert club_response_body["bookTitle"] == ["Not a valid string."]


def test_error_no_book_title_test():
    auth_body = {"username": USERNAME, "password": PASSWORD}
    auth_response = requests.post(API_URL + "/auth/token/", json=auth_body)
    access_token = auth_response.json()["access"]

    book_author = f"Some author"
    club_body = {
        "bookAuthors": book_author,
        "publicationYear": 2147483647,
        "description": "Hello world",
        "telegramChatLink": "https://t.me/qa.guru"
    }
    club_headers = {"Authorization": "Bearer " + access_token}
    club_response = requests.post(API_URL + "/clubs/", headers=club_headers, json=club_body)

    print("\nStatus code:", club_response.status_code)
    print("Headers:", club_response.headers)
    print("Body:", club_response.text)

    club_response_body = club_response.json()
    validate(club_response_body, schema=error_club_null)

    assert club_response.status_code == 400
    assert club_response_body["bookTitle"] == ["This field is required."]


def test_error_create_club_with_wrong_content_type():
    auth_body = {"username": USERNAME, "password": PASSWORD}
    auth_response = requests.post(API_URL + "/auth/token/", json=auth_body)
    access_token = auth_response.json()["access"]
    club_body = {
        "bookTitle": "Test Book",
        "bookAuthors": "Some author",
        "publicationYear": 2024,
        "description": "Some descr",
        "telegramChatLink": "https://t.me/qa.guru"
    }
    wrong_headers = {
        "Authorization": "Bearer " + access_token,
        "Content-Type": "application/pdf"
    }
    club_response = requests.post(
        API_URL + "/clubs/",
        headers=wrong_headers,
        json=club_body
    )

    assert club_response.status_code == 415, \
        f"Expected 415, got {club_response.status_code}"

    response_body = club_response.json()
    assert "detail" in response_body
    assert "Unsupported media type" in response_body["detail"]
    assert "application/pdf" in response_body["detail"]

    print(" Тест пройден: сервер отклонил неправильный Content-Type")


def test_error_create_club_with_invalid_token():
    club_body = {
        "bookTitle": "Test Book",
        "bookAuthors": "Some author",
        "publicationYear": 2024,
        "description": "Some descr",
        "telegramChatLink": "https://t.me/qa.guru"
    }
    headers = {
        "Authorization": "Bearer invalid_token_12345",
        "Content-Type": "application/json"
    }
    club_response = requests.post(
        API_URL + "/clubs/",
        headers=headers,
        json=club_body
    )
    print(f"\nStatus code (invalid token): {club_response.status_code}")
    assert club_response.status_code == 401
    print("Тест пройден: невалидный токен отклонен")


def test_error_create_club_without_authorization_header():
    club_body = {
        "bookTitle": "Test Book",
        "bookAuthors": "Some author",
        "publicationYear": 2024,
        "description": "Some descr",
        "telegramChatLink": "https://t.me/qa.guru"
    }
    headers = {"Content-Type": "application/json"}
    club_response = requests.post(
        API_URL + "/clubs/",
        headers=headers,
        json=club_body
    )
    print(f"\nStatus code (no auth): {club_response.status_code}")
    assert club_response.status_code == 401
    print(" Тест пройден: без авторизации доступ запрещен")


