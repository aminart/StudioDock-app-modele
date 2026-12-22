"""Protection contre les pages web ouvertes dans le navigateur (backend/securite.py)."""
import sys
from pathlib import Path

import pytest
from fastapi.testclient import TestClient

sys.path.insert(0, str(Path(__file__).resolve().parent.parent / "backend"))

from main import app  # noqa: E402

client = TestClient(app, base_url="http://127.0.0.1")
ACTION = "/api/exemple"  # à remplacer par une route POST de votre app
CORPS = {"texte": "deux mots"}


def test_adresse_inconnue_refusee():
    """DNS rebinding : un site fait pointer son propre domaine vers 127.0.0.1."""
    assert client.get("/api/ia", headers={"host": "piege.example.com"}).status_code == 403
    assert client.get("/health", headers={"host": "localhost:8090"}).status_code == 200


@pytest.mark.parametrize("entetes", [
    {"origin": "https://piege.example.com"},
    {"origin": "http://127.0.0.1:8020"},  # une autre app du poste
    {"origin": "null"},
    {"sec-fetch-site": "cross-site"},
])
def test_action_depuis_un_autre_site_refusee(entetes):
    assert client.post(ACTION, json=CORPS, headers=entetes).status_code == 403


@pytest.mark.parametrize("entetes", [
    {"origin": "http://127.0.0.1"},  # l'interface de l'app
    {"host": "localhost:5173", "origin": "http://localhost:5173"},  # l'interface en développement (npm run dev)
    {},  # sans navigateur : Studio Dock, autre app de serveur à serveur
])
def test_action_depuis_l_interface_acceptee(entetes):
    assert client.post(ACTION, json=CORPS, headers=entetes).status_code == 200


def test_entetes_de_protection():
    entetes = client.get("/health").headers
    assert entetes["x-frame-options"] == "DENY"
    assert entetes["cross-origin-resource-policy"] == "same-origin"
