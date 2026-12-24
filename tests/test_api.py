"""Routes de l'API."""
import cv2
import numpy as np
import pytest

from app import predict
from app.core.config import settings


def png(image: np.ndarray) -> bytes:
    return cv2.imencode(".png", image)[1].tobytes()


def envoyer(client, contenu: bytes, type_mime: str = "image/png", nom: str = "photo.png"):
    return client.post("/predict_emotion", files={"file": (nom, contenu, type_mime)})


@pytest.fixture
def un_visage(monkeypatch):
    """Simule la détection : aucune photo de personne n'est stockée dans le dépôt."""
    monkeypatch.setattr(predict, "detect_faces", lambda gray: np.array([[10, 10, 60, 60]]))


IMAGE = np.tile(np.arange(100, dtype=np.uint8), (100, 1))


def test_health(client):
    assert client.get("/health").json() == {"status": "ok"}


def test_prediction_enregistree_dans_l_historique(client, un_visage):
    reponse = envoyer(client, png(IMAGE))
    assert reponse.status_code == 200
    resultat = reponse.json()
    assert resultat["emotion"] in predict.EMOTIONS
    assert 100 / 7 <= resultat["confidence"] <= 100
    assert client.get("/history").json() == [resultat]


def test_historique_recent_d_abord_et_limite(client, un_visage):
    for _ in range(3):
        envoyer(client, png(IMAGE))
    assert [p["id"] for p in client.get("/history?limit=2").json()] == [3, 2]
    assert client.get("/history?limit=0").status_code == 422


def test_image_sans_visage(client):
    reponse = envoyer(client, png(np.zeros((100, 100), dtype=np.uint8)))
    assert reponse.status_code == 404
    assert client.get("/history").json() == []


@pytest.mark.parametrize("contenu", [b"", b"ceci n'est pas une image"])
def test_fichier_illisible(client, contenu):
    assert envoyer(client, contenu).status_code == 400


def test_type_refuse(client):
    assert envoyer(client, b"%PDF", "application/pdf").status_code == 400


def test_image_trop_lourde(client, monkeypatch):
    monkeypatch.setattr(settings, "MAX_UPLOAD_MB", 0)
    assert envoyer(client, png(IMAGE)).status_code == 413
