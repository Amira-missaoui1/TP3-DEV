
"""Application FastAPI de gestion de produits et d'opérations mathématiques."""

import socket

from fastapi import FastAPI

app = FastAPI()

items = {
    1: {"name": "Produit A"},
    2: {"name": "Produit B"}
}


@app.get("/")
def read_root():
    """Retourne un message de bienvenue."""
    return {"message": "it works !"}


@app.get("/addition")
def addition(a: int, b: int):
    """Calcule la somme de deux nombres entiers."""
    return {
        "result a+b=": a + b,
        "developer": "Dev1"
    }


@app.get("/subtract")
def subtract(a: int, b: int):
    """Calcule la différence entre deux nombres entiers."""
    return {
        "result a-b=": a - b,
        "developer": "Dev1"
    }


def get_local_ip():
    """Récupère l'adresse IP locale de la machine."""
    s = socket.socket(socket.AF_INET, socket.SOCK_DGRAM)
    try:
        s.connect(("8.8.8.8", 80))
        return s.getsockname()[0]
    except OSError:
        return "127.0.0.1"
    finally:
        s.close()


@app.get("/greeting")
def greeting(name: str):
    """Retourne un message personnalisé avec les informations de la machine."""
    return {
        "message": f"Hello, {name}",
        "developer": "Dev2",
        "hostname": socket.gethostname(),
        "IP": get_local_ip()
    }


@app.put("/update/{item_id}")
def update_item(item_id: int, name: str):
    """Modifie le nom d'un produit à partir de son identifiant."""
    if item_id not in items:
        return {"error": "Élément introuvable"}
    items[item_id]["name"] = name
    return {"message": "Élément modifié", "item": items[item_id]}


@app.post("/divide")
def divide(a: float, b: float):
    """Divise deux nombres en vérifiant que le diviseur n'est pas nul."""
    if b == 0:
        return {"error": "Division par zéro impossible"}
    return {"result": a / b}


@app.post("/multiply")
def multiply(a: float, b: float):
    """Calcule le produit de deux nombres."""
    return {"result": a * b}


@app.delete("/remove/{item_id}")
def remove_item(item_id: int):
    """Supprime un produit à partir de son identifiant."""
    if item_id not in items:
        return {"error": "Élément introuvable"}
    del items[item_id]
    return {"message": f"Élément {item_id} supprimé"}
