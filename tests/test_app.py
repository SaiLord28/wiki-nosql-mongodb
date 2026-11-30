import pytest
from unittest.mock import MagicMock

import app as app_module


@pytest.fixture
def client(monkeypatch):
    app_module.app.config.update(TESTING=True)
    mongo = MagicMock()
    mongo.admin.command.return_value = {"ok": 1}
    mongo_client = mongo
    monkeypatch.setattr(app_module, "mongo_client", mongo_client)

    collection = MagicMock()
    monkeypatch.setattr(app_module, "articulos", collection)
    return app_module.app.test_client(), collection


def test_index_requires_mongo(client):
    test_client, collection = client
    collection.distinct.return_value = ["Documentales"]
    collection.find.return_value.sort.return_value = []
    response = test_client.get("/")
    assert response.status_code == 200
    assert b"Wiki NoSQL" in response.data


def test_nuevo_rechaza_campos_incompletos(client):
    test_client, _ = client
    response = test_client.post("/articulos/nuevo", data={
        "titulo": "BD",
        "categoria": "",
        "resumen": "Corto",
        "secciones": "",
        "referencias": "",
    })
    assert response.status_code == 400
    assert b"El t" in response.data
