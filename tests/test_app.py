import pytest
from app import create_app


@pytest.fixture
def client():
    app = create_app("sqlite:///:memory:")   # fresh, throwaway DB per test
    app.config["TESTING"] = True
    return app.test_client()


def test_view_students(client):
    r = client.get("/")
    assert r.status_code == 200
    assert b"Student Management System" in r.data


def test_add_student(client):
    r = client.post("/add", data={"name": "Ali", "email": "ali@test.com"},
                    follow_redirects=True)
    assert b"Ali" in r.data


def test_update_student(client):
    client.post("/add", data={"name": "Sara", "email": "sara@test.com"})
    r = client.post("/update/1", data={"name": "Sara Khan", "email": "sara@test.com"},
                    follow_redirects=True)
    assert b"Sara Khan" in r.data


def test_delete_student(client):
    client.post("/add", data={"name": "Bilal", "email": "bilal@test.com"})
    r = client.post("/delete/1", follow_redirects=True)
    assert b"Bilal" not in r.data
