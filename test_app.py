from fastapi.testclient import TestClient
from app import app

client = TestClient(app)


def test_read_root():
    response = client.get("/")
    assert response.status_code == 200
    assert response.json() == {"message": "Hello"}


def test_predict_returns_prediction():
    response = client.post("/predict", json={"x": 6})
    data = response.json()

    assert response.status_code == 200
    assert "prediction" in data
    assert data["prediction"] is not None
    assert data["x"] == 6


def test_predict_correct_value():
    response = client.post("/predict", json={"x": 6})
    data = response.json()

    assert response.status_code == 200
    assert abs(data["prediction"] - 12.0) < 0.001


def test_info_endpoint():
    response = client.get("/info")
    data = response.json()

    assert response.status_code == 200
    assert data["model_type"] == "LinearRegression"
    assert data["number_of_features"] == 1
    assert data["training_samples"] == 5
    assert "model_version" in data


def test_health_endpoint():
    response = client.get("/health")
    assert response.status_code == 200
    assert response.json() == {"status": "ok"}