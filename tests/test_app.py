import pytest
from fastapi.testclient import TestClient
from app.main import app

client = TestClient(app)


def test_healthz():
	resp = client.get("/healthz")
	assert resp.status_code == 200
	assert resp.json() == {"status": "ok"}


def test_root_html():
	resp = client.get("/")
	assert resp.status_code == 200
	assert "Welcome to your FastAPI starter app" in resp.text


def test_items_crud():
	# empty list
	resp = client.get("/api/items")
	assert resp.status_code == 200
	assert resp.json() == []
	
	# create
	resp = client.post("/api/items", json={"id": 1, "name": "Widget"})
	assert resp.status_code == 201
	
	# get item
	resp = client.get("/api/items/1")
	assert resp.status_code == 200
	assert resp.json()["name"] == "Widget"
	
	# conflict
	resp = client.post("/api/items", json={"id": 1, "name": "Widget"})
	assert resp.status_code == 409
	
	# delete
	resp = client.delete("/api/items/1")
	assert resp.status_code == 204
	
	# not found after delete
	resp = client.get("/api/items/1")
	assert resp.status_code == 404