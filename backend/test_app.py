import pytest
from app import app

@pytest.fixture
def client():
    app.config["TESTING"] = True
    with app.test_client() as client:
        yield client


def test_health(client):
    r = client.get("/api/health")
    assert r.status_code == 200
    assert r.get_json()["status"] == "ok"


def test_products_all(client):
    r = client.get("/api/products")
    data = r.get_json()
    assert r.status_code == 200
    assert data["count"] == 9


def test_products_filter(client):
    r = client.get("/api/products?category=pains")
    data = r.get_json()
    assert data["count"] == 3


def test_product_by_id(client):
    r = client.get("/api/products/1")
    data = r.get_json()
    assert data["name"] == "Baguette Tradition"


def test_product_not_found(client):
    r = client.get("/api/products/999")
    assert r.status_code == 404


def test_horaires(client):
    r = client.get("/api/horaires")
    data = r.get_json()
    assert len(data["horaires"]) == 7


def test_stats(client):
    r = client.get("/api/stats")
    data = r.get_json()
    assert data["produits"] == 9
    assert "pains" in data["categories"]


def test_contact_valid(client):
    r = client.post("/api/contact", json={
        "name": "Charles", "email": "c@test.com", "message": "Bravo !"
    })
    assert r.status_code == 200
    assert r.get_json()["success"] is True


def test_contact_missing_fields(client):
    r = client.post("/api/contact", json={"name": "Charles"})
    assert r.status_code == 400
