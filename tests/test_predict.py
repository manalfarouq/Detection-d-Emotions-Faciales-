"""Modèle et prétraitement."""
import cv2
import numpy as np

from app import predict
from app.core.config import Settings


def test_le_modele_correspond_aux_sept_emotions():
    modele = predict.get_model()
    assert modele.input_shape == (None, 48, 48, 1)
    assert modele.output_shape == (None, len(predict.EMOTIONS))


def test_le_plus_grand_visage_est_choisi(monkeypatch):
    vus = []

    def faux_modele(entree, training):
        vus.append(entree)
        return np.eye(7, dtype="float32")[[3]]

    image = np.zeros((200, 200), dtype=np.uint8)
    image[100:180, 100:180] = 255  # seul le grand visage est blanc
    monkeypatch.setattr(predict, "detect_faces", lambda g: [(0, 0, 40, 40), (100, 100, 80, 80)])
    monkeypatch.setattr(predict, "get_model", lambda: faux_modele)

    resultat = predict.predict_emotion(cv2.imencode(".png", image)[1].tobytes())

    assert resultat == predict.Resultat("happy", 100.0)
    assert vus[0].shape == (1, 48, 48, 1)
    assert vus[0].min() == 1.0  # pixels ramenés entre 0 et 1, comme à l'entraînement


def test_mot_de_passe_avec_caracteres_speciaux():
    config = Settings(USER_DB="u", PASSWORD="p@ss/word", HOST="h", PORT=5432, DATABASE="d")
    assert config.DATABASE_URL == "postgresql+psycopg2://u:p%40ss%2Fword@h:5432/d"
