import pytest
from app import app


@pytest.fixture
def client():
    app.config["TESTING"] = True
    with app.test_client() as client:
        yield client


def test_home_returns_200(client):
    response = client.get("/")
    assert response.status_code == 200


def test_home_message(client):
    response = client.get("/")
    data = response.get_json()
    assert data["message"] == "Weather API is running"


def test_health_returns_200(client):
    response = client.get("/health")
    assert response.status_code == 200


def test_health_status(client):
    response = client.get("/health")
    data = response.get_json()
    assert data["status"] == "healthy"


def test_weather_sans_city_retourne_400(client):
    response = client.get("/weather")
    assert response.status_code == 400


def test_weather_avec_city(client):
    response = client.get("/weather?city=Abidjan")
    assert response.status_code == 200
    data = response.get_json()
    assert data["city"] == "Abidjan"
    assert "temperature" in data


def test_forecast_sans_city_retourne_400(client):
    response = client.get("/forecast")
    assert response.status_code == 400


def test_forecast_avec_city(client):
    response = client.get("/forecast?city=Abidjan")
    assert response.status_code == 200
    data = response.get_json()
    assert "forecast" in data
    assert len(data["forecast"]) == 2
