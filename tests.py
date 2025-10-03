import pytest
from fastapi.testclient import TestClient
from .main import app, get_db
from .database import Base, engine, SessionLocal

Base.metadata.create_all(bind=engine)

client = TestClient(app)

# override DB for tests
def override_get_db():
    try:
        db = SessionLocal()
        yield db
    finally:
        db.close()

app.dependency_overrides[get_db] = override_get_db

def test_crud_and_stock():
# create product
    resp = client.post("/products/", json={"name": "Widget", "description": "A widget", "stock_quantity": 10, "low_stock_threshold": 5})
    assert resp.status_code == 200
    product = resp.json()
    pid = product["id"]

# increase stock
    resp = client.post(f"/products/{pid}/increase_stock", json={"amount": 5})
    assert resp.status_code == 200
    assert resp.json()["stock_quantity"] == 15
    
# decrease stock success
    resp = client.post(f"/products/{pid}/decrease_stock", json={"amount":   10})
    assert resp.status_code == 200
    assert resp.json()["stock_quantity"] == 5


# decrease stock insufficient
    resp = client.post(f"/products/{pid}/decrease_stock", json={"amount":99})
    assert resp.status_code == 400

# low stock
    resp = client.get("/products/low_stock")
    assert resp.status_code == 200
    data = resp.json()
    assert any(p["id"] == pid for p in data)
