"""API de détection d'émotions faciales."""
import logging
import time
from contextlib import asynccontextmanager

from fastapi import Depends, FastAPI, File, HTTPException, Query, Request, UploadFile
from sqlalchemy import text
from sqlalchemy.exc import SQLAlchemyError
from sqlalchemy.orm import Session

from app import predict
from app.core.config import settings
from app.database import engine, get_db
from app.models import Base, Prediction

logging.basicConfig(level=logging.INFO, format="%(asctime)s %(levelname)s %(name)s %(message)s")
logger = logging.getLogger("emotions")

TYPES_AUTORISES = {"image/jpeg", "image/png"}


@asynccontextmanager
async def lifespan(app: FastAPI):
    Base.metadata.create_all(bind=engine)
    predict.get_model()  # charger le modèle maintenant, pas pendant la première requête
    yield


app = FastAPI(title="Emotion Detection API", lifespan=lifespan)


@app.middleware("http")
async def journaliser(request: Request, call_next):
    """Une ligne par requête : route, statut et durée. Jamais le contenu de l'image."""
    debut = time.perf_counter()
    reponse = await call_next(request)
    duree = (time.perf_counter() - debut) * 1000
    logger.info(
        "method=%s path=%s status=%s duration_ms=%.0f",
        request.method, request.url.path, reponse.status_code, duree,
    )
    return reponse


def _afficher(prediction: Prediction) -> dict:
    return {
        "id": prediction.id,
        "emotion": prediction.predicted_emotion,
        "confidence": round(prediction.confidence, 2),
        "date": prediction.created_at.strftime("%d/%m/%Y %H:%M:%S"),
    }


@app.get("/")
def home():
    return {"message": "Bienvenue sur l'API de Détection d'Émotions Faciales!"}


@app.get("/health")
def health(db: Session = Depends(get_db)):
    try:
        db.execute(text("SELECT 1"))
    except SQLAlchemyError as erreur:
        logger.error("base de données injoignable : %s", type(erreur).__name__)
        raise HTTPException(status_code=503, detail="Base de données injoignable.") from erreur
    return {"status": "ok"}


@app.post("/predict_emotion")
def predict_emotion_endpoint(file: UploadFile = File(...), db: Session = Depends(get_db)):
    if file.content_type not in TYPES_AUTORISES:
        raise HTTPException(status_code=400, detail=f"Type non autorisé: {file.content_type}")

    limite = settings.MAX_UPLOAD_MB * 1024 * 1024
    contenu = file.file.read(limite + 1)
    if len(contenu) > limite:
        raise HTTPException(
            status_code=413, detail=f"Image trop lourde : {settings.MAX_UPLOAD_MB} Mo maximum."
        )

    try:
        resultat = predict.predict_emotion(contenu)
    except predict.ImageIllisible as erreur:
        raise HTTPException(status_code=400, detail=str(erreur)) from erreur
    except predict.AucunVisage as erreur:
        raise HTTPException(status_code=404, detail=str(erreur)) from erreur

    prediction = Prediction(
        predicted_emotion=resultat.emotion, confidence=resultat.confidence
    )
    db.add(prediction)
    db.commit()
    db.refresh(prediction)
    return _afficher(prediction)


@app.get("/history")
def get_history(limit: int = Query(50, ge=1, le=200), db: Session = Depends(get_db)):
    """Dernières prédictions enregistrées, de la plus récente à la plus ancienne."""
    predictions = (
        db.query(Prediction)
        .order_by(Prediction.created_at.desc(), Prediction.id.desc())
        .limit(limit)
        .all()
    )
    return [_afficher(p) for p in predictions]
