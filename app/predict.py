"""Détection du visage (Haar Cascade), puis classification de l'émotion (CNN)."""
from dataclasses import dataclass
from functools import lru_cache

import cv2
import numpy as np

from app.core.config import settings

# Ordre des dossiers d'entraînement : ne pas modifier sans réentraîner le modèle
EMOTIONS = ["angry", "disgust", "fear", "happy", "neutral", "sad", "surprise"]


class ImageIllisible(ValueError):
    """Le fichier reçu n'est pas une image."""


class AucunVisage(ValueError):
    """Aucun visage détecté dans l'image."""


@dataclass(frozen=True)
class Resultat:
    emotion: str
    confidence: float  # en pourcentage


@lru_cache
def get_model():
    # Importé ici : TensorFlow met plusieurs secondes à charger
    import tensorflow as tf

    return tf.keras.models.load_model(settings.MODEL_PATH)


@lru_cache
def get_cascade() -> cv2.CascadeClassifier:
    cascade = cv2.CascadeClassifier(str(settings.CASCADE_PATH))
    if cascade.empty():
        raise RuntimeError(f"Détecteur de visages introuvable : {settings.CASCADE_PATH}")
    return cascade


def detect_faces(gray_img: np.ndarray):
    return get_cascade().detectMultiScale(
        gray_img, scaleFactor=1.1, minNeighbors=10, minSize=(30, 30)
    )


def predict_emotion(contenu: bytes) -> Resultat:
    """Prédit l'émotion du plus grand visage de l'image."""
    if not contenu:
        raise ImageIllisible("Fichier vide.")
    gray = cv2.imdecode(np.frombuffer(contenu, np.uint8), cv2.IMREAD_GRAYSCALE)
    if gray is None:
        raise ImageIllisible("Impossible de lire l'image.")

    faces = detect_faces(gray)
    if len(faces) == 0:
        raise AucunVisage("Aucun visage détecté.")

    # L'ordre d'OpenCV est arbitraire : le plus grand visage est le sujet probable
    x, y, w, h = max(faces, key=lambda f: f[2] * f[3])
    visage = cv2.resize(gray[y : y + h, x : x + w], (48, 48)).astype("float32") / 255.0

    # Appel direct : plus rapide que model.predict() pour une seule image
    scores = np.asarray(get_model()(visage[np.newaxis, ..., np.newaxis], training=False))[0]
    classe = int(np.argmax(scores))
    return Resultat(EMOTIONS[classe], round(float(scores[classe]) * 100, 2))
