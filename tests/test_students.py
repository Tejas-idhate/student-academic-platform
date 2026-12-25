import pytest
from app import create_app
from database.db import db


@pytest.fixture
def client():
    db.students.clear()

    app = create_app()
    app.config["TESTING"] = True

    with app.test_client() as client:
        yield client


def test_add_student(client):
    response = client.post(
        "/students",
        json={
            "name": "Aarav",
            "email": "aarav@gmail.com"
        }
    )

    assert response.status_code == 201
    assert response.json["name"] == "Aarav"


def test_get_students(client):
    client.post(
        "/students",
        json={
            "name": "Aarav",
            "email": "aarav@gmail.com"
        }
    )

    response = client.get("/students")

    assert response.status_code == 200
    assert len(response.json["students"]) == 1
