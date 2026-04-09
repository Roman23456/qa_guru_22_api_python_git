import string

import requests
import random
from jsonschema import validate

from shemas.change_club_schema import change_club

BASE_URL = "https://book-club.qa.guru/api/v1/"
CLUB_ID = 504

USERNAME = "Roman"
PASSWORD = "1234"


def test_change_club():
    auth_body = {"username": USERNAME, "password": PASSWORD}
    auth_response = requests.post(BASE_URL + "auth/token/", json=auth_body)
    access_token = auth_response.json()["access"]

    random_title = "".join(random.choices(string.ascii_letters, k=8))
    book_title = f"{random_title} {random.randint(1000, 9999)}"

    random_author = "".join(random.choices(string.ascii_letters, k=10))
    book_author = f"{random_author} {random.randint(1, 100)}"

    random_desc = "".join(random.choices(string.ascii_lowercase, k=15))
    description = f"{random_desc} description"

    club_body = {
        "bookTitle": book_title,
        "bookAuthors": book_author,
        "publicationYear": random.randint(1900, 2026),
        "description": description,
        "telegramChatLink": f"https://t.me/{''.join(random.choices(string.ascii_lowercase, k=8))}",
    }

    club_headers = {"Authorization": "Bearer " + access_token}

    club_response = requests.patch(
        BASE_URL + f"clubs/{CLUB_ID}/", headers=club_headers, json=club_body
    )

    print("\nStatus code:", club_response.status_code)
    print("Headers:", club_response.headers)
    print("Body:", club_response.text)

    assert (
        club_response.status_code == 200
    ), f"Expected 200, got {club_response.status_code}"

    club_response_body = club_response.json()
    validate(club_response_body, schema=change_club)

    assert club_response_body["id"] == CLUB_ID
    assert club_response_body["bookTitle"] == book_title
    print(f"\nКлуб {CLUB_ID} успешно обновлен!")
    print(f"  Новое название книги: {book_title}")


def test_change_club_missing_fields():
    auth_body = {"username": USERNAME, "password": PASSWORD}
    auth_response = requests.post(BASE_URL + "auth/token/", json=auth_body)
    access_token = auth_response.json()["access"]
    club_headers = {"Authorization": "Bearer " + access_token}

    print("\n=== Тест 1: Пустой body ===")
    empty_body = {}

    club_response = requests.put(
        BASE_URL + f"clubs/{CLUB_ID}/", headers=club_headers, json=empty_body
    )

    print("Status code:", club_response.status_code)
    print("Response:", club_response.text)

    assert (
        club_response.status_code == 400
    ), f"Ожидался 400 при пустом body, получен: {club_response.status_code}"

    print("\n=== Тест 2: Отсутствует bookTitle ===")
    body_no_title = {
        "bookAuthors": "Test Author",
        "publicationYear": 2020,
        "description": "Test description",
        "telegramChatLink": "https://t.me/test",
    }

    club_response = requests.put(
        BASE_URL + f"clubs/{CLUB_ID}/", headers=club_headers, json=body_no_title
    )

    print("Status code:", club_response.status_code)
    print("Response:", club_response.text)

    assert (
        club_response.status_code == 400
    ), f"Ожидался 400 при отсутствии bookTitle, получен: {club_response.status_code}"

    print("\n=== Тест 3: Отсутствует bookAuthors ===")
    body_no_author = {
        "bookTitle": "Test Book",
        "publicationYear": 2020,
        "description": "Test description",
        "telegramChatLink": "https://t.me/test",
    }

    club_response = requests.put(
        BASE_URL + f"clubs/{CLUB_ID}/", headers=club_headers, json=body_no_author
    )

    print("Status code:", club_response.status_code)
    print("Response:", club_response.text)

    assert (
        club_response.status_code == 400
    ), f"Ожидался 400 при отсутствии bookAuthors, получен: {club_response.status_code}"

    print("\n=== Тест 4: Отсутствует publicationYear ===")
    body_no_year = {
        "bookTitle": "Test Book",
        "bookAuthors": "Test Author",
        "description": "Test description",
        "telegramChatLink": "https://t.me/test",
    }

    club_response = requests.put(
        BASE_URL + f"clubs/{CLUB_ID}/", headers=club_headers, json=body_no_year
    )

    print("Status code:", club_response.status_code)
    print("Response:", club_response.text)

    assert (
        club_response.status_code == 400
    ), f"Ожидался 400 при отсутствии publicationYear, получен: {club_response.status_code}"

    print("\n=== Тест 5: Отсутствует description ===")
    body_no_desc = {
        "bookTitle": "Test Book",
        "bookAuthors": "Test Author",
        "publicationYear": 2020,
        "telegramChatLink": "https://t.me/test",
    }

    club_response = requests.put(
        BASE_URL + f"clubs/{CLUB_ID}/", headers=club_headers, json=body_no_desc
    )

    print("Status code:", club_response.status_code)
    print("Response:", club_response.text)

    assert (
        club_response.status_code == 400
    ), f"Ожидался 400 при отсутствии description, получен: {club_response.status_code}"

    print("\nВсе тесты на валидацию полей пройдены!")
