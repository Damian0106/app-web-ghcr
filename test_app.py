import pytest

from app import app as flask_app, sumar


@pytest.fixture
def client():
    flask_app.config["TESTING"] = True
    with flask_app.test_client() as c:
        yield c


def test_sumar_numeros_positivos():
    assert sumar(2, 3) == 5


def test_sumar_numeros_negativos():
    assert sumar(-2, -3) == -5


def test_inicio_responde_200(client):
    respuesta = client.get("/")
    assert respuesta.status_code == 200
    assert "mensaje" in respuesta.get_json()


def test_health_responde_ok(client):
    respuesta = client.get("/health")
    assert respuesta.status_code == 200
    assert respuesta.get_json() == {"estado": "ok"}


def test_ruta_sumar_devuelve_resultado(client):
    respuesta = client.get("/sumar/4/5")
    assert respuesta.status_code == 200
    assert respuesta.get_json()["resultado"] == 9


def test_ruta_sumar_con_texto_devuelve_404(client):
    assert client.get("/sumar/a/5").status_code == 404
