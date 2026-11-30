
from fastapi.testclient import TestClient
from main import app
import main

client = TestClient(app)


def test_subtract():
    response = client.get("/subtract", params={"a": 10, "b": 4})

    assert response.status_code == 200
    assert response.json() == {
        "result a-b=": 6,
        "developer": "Dev1"
    }

def test_read_root():
    response = client.get("/")

    assert response.status_code == 200
    assert response.json() == {
        "message": "it works !"
    }

def test_addition():
    response = client.get("/addition", params={"a": 3, "b": 5})

    assert response.status_code == 200
    assert response.json() == {
        "result a+b=": 8,
        "developer": "Dev1"
    }

def test_greeting(monkeypatch):
    monkeypatch.setattr(main, "get_local_ip", lambda: "192.0.2.1")

    response = client.get("/greeting", params={"name": "Amira"})

    assert response.status_code == 200

    data = response.json()

    assert data["message"] == "Hello, Amira"
    assert data["developer"] == "Dev2"
    assert data["hostname"] == main.socket.gethostname()
    assert data["IP"] == "192.0.2.1"



def test_update_item_success(monkeypatch):
    monkeypatch.setitem(main.items, 1, {"name": "Produit A"})

    response = client.put(
        "/update/1",
        params={"name": "Nouveau Produit"}
    )

    assert response.status_code == 200
    assert response.json() == {
        "message": "Élément modifié",
        "item": {"name": "Nouveau Produit"}
    }


def test_update_item_not_found():
    response = client.put(
        "/update/99",
        params={"name": "Nouveau Produit"}
    )

    assert response.status_code == 200
    assert response.json() == {
        "error": "Élément introuvable"
    }
def test_divide_success():
    response = client.post(
        "/divide",
        params={"a": 10, "b": 2}
    )

    assert response.status_code == 200
    assert response.json() == {"result": 5}


def test_divide_by_zero():
    response = client.post(
        "/divide",
        params={"a": 10, "b": 0}
    )

    assert response.status_code == 200
    assert response.json() == {
        "error": "Division par zéro impossible"
    }
def test_multiply():
    response = client.post(
        "/multiply",
        params={"a": 4, "b": 5}
    )

    assert response.status_code == 200
    assert response.json() == {"result": 20}

def test_remove_item_success(monkeypatch):
    monkeypatch.setitem(main.items, 99, {"name": "Produit temporaire"})

    response = client.delete("/remove/99")

    assert response.status_code == 200
    assert response.json() == {
        "message": "Élément 99 supprimé"
    }
    assert 99 not in main.items
def test_remove_item_not_found():
    response = client.delete("/remove/99")

    assert response.status_code == 200
    assert response.json() == {
        "error": "Élément introuvable"
    }



def test_get_local_ip_success(monkeypatch):
    class FakeSocket:
        def connect(self, address):
            pass

        def getsockname(self):
            return ("192.0.2.10", 12345)

        def close(self):
            pass

    fake_socket = FakeSocket()

    monkeypatch.setattr(
        main.socket,
        "socket",
        lambda *args: fake_socket
    )

    assert main.get_local_ip() == "192.0.2.10"


def test_get_local_ip_error(monkeypatch):
    class FakeSocket:
        def connect(self, address):
            raise OSError("Network error")

        def close(self):
            pass

    fake_socket = FakeSocket()

    monkeypatch.setattr(
        main.socket,
        "socket",
        lambda *args: fake_socket
    )

    assert main.get_local_ip() == "127.0.0.1"
