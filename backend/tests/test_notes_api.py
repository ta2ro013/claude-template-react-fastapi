from fastapi.testclient import TestClient


def test_list_notes_is_empty(client: TestClient) -> None:
    # --------
    # Arrange
    # --------
    path = "/api/notes"

    # --------
    # Act
    # --------
    response = client.get(path)

    # --------
    # Assert
    # --------
    assert response.status_code == 200
    assert response.json() == []


def test_create_note_trims_title_and_body(client: TestClient) -> None:
    # --------
    # Arrange
    # --------
    payload = {"title": "  買い物  ", "body": " 牛乳 "}

    # --------
    # Act
    # --------
    response = client.post("/api/notes", json=payload)

    # --------
    # Assert
    # --------
    assert response.status_code == 201
    assert response.json()["title"] == "買い物"
    assert response.json()["body"] == "牛乳"


def test_get_note(client: TestClient) -> None:
    # --------
    # Arrange
    # --------
    created = client.post("/api/notes", json={"title": "買い物", "body": "牛乳"})
    note_id = created.json()["id"]

    # --------
    # Act
    # --------
    response = client.get(f"/api/notes/{note_id}")

    # --------
    # Assert
    # --------
    assert response.status_code == 200
    assert response.json()["title"] == "買い物"


def test_update_note_changes_only_the_given_field(client: TestClient) -> None:
    # --------
    # Arrange
    # --------
    created = client.post("/api/notes", json={"title": "買い物", "body": "牛乳"})
    note_id = created.json()["id"]

    # --------
    # Act
    # --------
    response = client.patch(f"/api/notes/{note_id}", json={"body": "牛乳と卵"})

    # --------
    # Assert
    # --------
    body = response.json()
    assert response.status_code == 200
    assert body["title"] == "買い物"
    assert body["body"] == "牛乳と卵"


def test_list_notes_returns_created_note(client: TestClient) -> None:
    # --------
    # Arrange
    # --------
    created = client.post("/api/notes", json={"title": "買い物", "body": "牛乳"})
    note_id = created.json()["id"]

    # --------
    # Act
    # --------
    response = client.get("/api/notes")

    # --------
    # Assert
    # --------
    assert response.status_code == 200
    assert [item["id"] for item in response.json()] == [note_id]


def test_delete_note(client: TestClient) -> None:
    # --------
    # Arrange
    # --------
    created = client.post("/api/notes", json={"title": "買い物", "body": "牛乳"})
    note_id = created.json()["id"]

    # --------
    # Act
    # --------
    response = client.delete(f"/api/notes/{note_id}")

    # --------
    # Assert
    # --------
    assert response.status_code == 204
    assert response.content == b""


def test_get_note_returns_404_after_delete(client: TestClient) -> None:
    # --------
    # Arrange
    # --------
    created = client.post("/api/notes", json={"title": "買い物", "body": "牛乳"})
    note_id = created.json()["id"]
    client.delete(f"/api/notes/{note_id}")

    # --------
    # Act
    # --------
    response = client.get(f"/api/notes/{note_id}")

    # --------
    # Assert
    # --------
    assert response.status_code == 404
    assert response.json()["detail"]


def test_create_note_rejects_blank_title(client: TestClient) -> None:
    # --------
    # Arrange
    # --------
    payload = {"title": "   ", "body": ""}

    # --------
    # Act
    # --------
    response = client.post("/api/notes", json=payload)

    # --------
    # Assert
    # --------
    assert response.status_code == 422


def test_create_note_rejects_missing_title(client: TestClient) -> None:
    # --------
    # Arrange
    # --------
    payload = {"body": "本文だけ"}

    # --------
    # Act
    # --------
    response = client.post("/api/notes", json=payload)

    # --------
    # Assert
    # --------
    assert response.status_code == 422


def test_get_note_rejects_invalid_id(client: TestClient) -> None:
    # --------
    # Arrange
    # --------
    path = "/api/notes/not-a-uuid"

    # --------
    # Act
    # --------
    response = client.get(path)

    # --------
    # Assert
    # --------
    assert response.status_code == 422
