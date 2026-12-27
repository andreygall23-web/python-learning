from fastapi.testclient import TestClient
from notes_api import app

client = TestClient(app)

def test_get_all_notes():
    response = client.get("/notes")
    assert response.status_code == 200
    assert isinstance(response.json(), list)


def test_get_note_by_id():
    response = client.get("/notes/5563")
    assert response.status_code == 404

def test_get_one_note():
    # Сначала создаём заметку
    create_resp = client.post("/notes", json={"title": "Для теста", "content": "Текст"})
    assert create_resp.status_code == 200
    note_id = create_resp.json()["id"]
    
    # Теперь проверяем её получение
    response = client.get(f"/notes/{note_id}")
    assert response.status_code == 200
    assert response.json()["title"] == "Для теста"

def test_create_note():
    response = client.post("/notes", json={"title": "Тестовая заметка", "content": "Привет"})
    assert response.status_code == 200
    #note_id = response.json()["id"]
    assert "id" in response.json()

def test_delete_note():
    response = client.post("/notes", json={"title": "Тестовая заметка", "content": "Привет"})
    assert response.status_code == 200
    note_id = response.json()["id"]

    delete_resp = client.delete(f"/notes/{note_id}")
    assert delete_resp.status_code == 200
