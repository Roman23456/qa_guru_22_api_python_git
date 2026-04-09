import requests


def test_get_single_club_full_validation():

    list_response = requests.get("https://book-club.qa.guru/api/v1/clubs/")
    assert list_response.status_code == 200, "Не удалось получить список клубов"

    clubs_data = list_response.json()
    assert len(clubs_data["results"]) > 0, "Список клубов пуст"

    club_id = clubs_data["results"][0]["id"]

    club_response = requests.get(f"https://book-club.qa.guru/api/v1/clubs/{club_id}/")
    assert club_response.status_code == 200, f"Не удалось получить клуб {club_id}"

    club_body = club_response.json()

    assert "id" in club_body
    assert "bookTitle" in club_body
    assert "bookAuthors" in club_body
    assert "publicationYear" in club_body
    assert "description" in club_body
    assert "telegramChatLink" in club_body
    assert "owner" in club_body
    assert "members" in club_body
    assert "reviews" in club_body
    assert "created" in club_body
    assert "modified" in club_body

    assert isinstance(club_body["id"], int)
    assert isinstance(club_body["bookTitle"], str)
    assert isinstance(club_body["bookAuthors"], str)
    assert isinstance(club_body["publicationYear"], int)
    assert isinstance(club_body["description"], str)
    assert isinstance(club_body["telegramChatLink"], str)
    assert isinstance(club_body["owner"], int)
    assert isinstance(club_body["members"], list)
    assert isinstance(club_body["reviews"], list)
    assert isinstance(club_body["created"], str)
    assert club_body["modified"] is None or isinstance(club_body["modified"], str)

    assert club_body["id"] > 0
    assert len(club_body["bookTitle"].strip()) > 0
    assert len(club_body["bookAuthors"].strip()) > 0
    assert 1000 <= club_body["publicationYear"] <= 2100
    assert club_body["owner"] in club_body["members"]

    print(f"\nКлуб {club_id} успешно получен и проверен:")
    print(f"   Название: {club_body['bookTitle']}")
    print(f"   Автор: {club_body['bookAuthors']}")
    print(f"   Год: {club_body['publicationYear']}")
    print(f"   Владелец: {club_body['owner']}")
