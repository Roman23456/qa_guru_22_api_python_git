import requests
import random

API_URL = "https://book-club.qa.guru/api/v1"
USERNAME = "Roman"
PASSWORD = "1234"


def test_delete_club():
    auth_body = {"username": USERNAME, "password": PASSWORD}
    auth_response = requests.post(API_URL + "/auth/token/", json=auth_body)
    access_token = auth_response.json()["access"]
    headers = {"Authorization": "Bearer " + access_token}

    unique_title = f"Book to Delete {random.randint(1000, 9999)}"

    create_body = {
        "bookTitle": unique_title,
        "bookAuthors": "Test Author",
        "publicationYear": 2024,
        "description": "Temp description",
        "telegramChatLink": "https://t.me/test",
    }

    create_response = requests.post(
        API_URL + "/clubs/", headers=headers, json=create_body
    )
    assert (
        create_response.status_code == 201
    ), f"Не удалось создать клуб: {create_response.text}"

    club_id = create_response.json()["id"]
    print(f"Создан клуб с ID: {club_id}")

    delete_response = requests.delete(API_URL + f"/clubs/{club_id}/", headers=headers)

    print(f"\nStatus code DELETE: {delete_response.status_code}")

    assert (
        delete_response.status_code == 204
    ), f"Ожидался код 204 при удалении, получен: {delete_response.status_code}"

    get_response = requests.get(API_URL + f"/clubs/{club_id}/", headers=headers)

    print(f"Status code GET (после удаления): {get_response.status_code}")

    assert (
        get_response.status_code == 404
    ), f"Ожидался код 404 (клуб не найден), но пришел: {get_response.status_code}"

    print("Тест пройден: Клуб успешно удален и больше не доступен по GET")
