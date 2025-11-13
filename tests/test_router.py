from fastapi.testclient import TestClient
from src.container_service.app import app

client = TestClient(app)

def test_read_root():
    response = client.get("/")
    assert response.status_code == 200
    assert response.json() == {"message": "Welcome to the Container Service API"}

def test_create_container():
    response = client.post("/containers", json={"id": 1, "name": "test", "status": "running"})
    assert response.status_code == 201
    assert response.json() == {"id": 1, "name": "test", "status": "running"}

def test_get_container():
    response = client.get("/containers/1")
    assert response.status_code == 200
    assert response.json() == {"id": 1, "name": "test", "status": "running"}

def test_get_all_containers():
    response = client.get("/containers")
    assert response.status_code == 200
    assert response.json() == [{"id": 1, "name": "test", "status": "running"}]

def test_update_container():
    response = client.put("/containers/1", json={"id": 1, "name": "test2", "status": "stopped"})
    assert response.status_code == 200
    assert response.json() == {"id": 1, "name": "test2", "status": "stopped"}

def test_delete_container():
    response = client.delete("/containers/1")
    assert response.status_code == 204

def test_create_resource():
    response = client.post("/resources", json={"resource_id": 1, "resource_type": "cpu", "container_id": 1})
    assert response.status_code == 201
    assert response.json() == {"resource_id": 1, "resource_type": "cpu", "container_id": 1}

def test_get_resource():
    response = client.get("/resources/1")
    assert response.status_code == 200
    assert response.json() == {"resource_id": 1, "resource_type": "cpu", "container_id": 1}

def test_get_all_resources():
    response = client.get("/resources")
    assert response.status_code == 200
    assert response.json() == [{"resource_id": 1, "resource_type": "cpu", "container_id": 1}]

def test_update_resource():
    response = client.put("/resources/1", json={"resource_id": 1, "resource_type": "memory", "container_id": 1})
    assert response.status_code == 200
    assert response.json() == {"resource_id": 1, "resource_type": "memory", "container_id": 1}

def test_delete_resource():
    response = client.delete("/resources/1")
    assert response.status_code == 204
