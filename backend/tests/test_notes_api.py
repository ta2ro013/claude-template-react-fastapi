from fastapi.testclient import TestClient


def test_notes_crud(client: TestClient) -> None:
    empty = client.get("/api/notes")
    assert empty.status_code == 200
    assert empty.json() == []

    created = client.post("/api/notes", json={"title": "  買い物  ", "body": " 牛乳 "})
    assert created.status_code == 201
    payload = created.json()
    assert payload["title"] == "買い物"
    assert payload["body"] == "牛乳"
    note_id = payload["id"]

    fetched = client.get(f"/api/notes/{note_id}")
    assert fetched.status_code == 200
    assert fetched.json()["title"] == "買い物"

    updated = client.patch(f"/api/notes/{note_id}", json={"body": "牛乳と卵"})
    assert updated.status_code == 200
    assert updated.json()["title"] == "買い物"
    assert updated.json()["body"] == "牛乳と卵"

    listed = client.get("/api/notes")
    assert listed.status_code == 200
    assert [item["id"] for item in listed.json()] == [note_id]

    deleted = client.delete(f"/api/notes/{note_id}")
    assert deleted.status_code == 204
    assert deleted.content == b""

    missing = client.get(f"/api/notes/{note_id}")
    assert missing.status_code == 404
    assert missing.json()["detail"]


def test_rejects_blank_title_and_bad_id(client: TestClient) -> None:
    blank = client.post("/api/notes", json={"title": "   ", "body": ""})
    assert blank.status_code == 422

    missing_title = client.post("/api/notes", json={"body": "本文だけ"})
    assert missing_title.status_code == 422

    bad_id = client.get("/api/notes/not-a-uuid")
    assert bad_id.status_code == 422
