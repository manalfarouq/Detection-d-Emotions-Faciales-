# Guide d'utilisation

## Sans Docker

Il faut Python 3.11 ou 3.12, [Poetry](https://python-poetry.org) et une base PostgreSQL. Les valeurs de `.env` doivent correspondre à cette base.

```bash
poetry install
cp .env.example .env
poetry run uvicorn app.main:app --reload
```

Les tables sont créées au démarrage. Pour ouvrir les notebooks : `poetry install --with notebooks`.

## Variables d'environnement

| Variable | Rôle |
|----------|------|
| `USER_DB`, `PASSWORD` | Compte PostgreSQL |
| `HOST`, `PORT`, `DATABASE` | Adresse et nom de la base |
| `MAX_UPLOAD_MB` | Taille maximale d'une image, 5 Mo par défaut |

## Où est le code

| Fichier | Rôle |
|---|---|
| `app/main.py` | Routes de l'API |
| `app/predict.py` | Visage, puis expression |
| `app/models.py`, `app/database.py` | Table des prédictions et connexion |
| `notebooks/train_cnn.ipynb` | Entraînement |
| `notebooks/test_model_image.ipynb` | Essai de deux détecteurs de visages |
