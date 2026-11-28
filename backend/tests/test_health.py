from fastapi.testclient import TestClient


def test_health(client: TestClient) -> None:
    # --------
    # Arrange
    # --------
    path = "/api/health"

    # --------
    # Act
    # --------
    response = client.get(path)

    # --------
    # Assert
    # --------
    assert response.status_code == 200
    assert response.json() == {"status": "ok"}
