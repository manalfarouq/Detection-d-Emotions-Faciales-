# API de Détection d'Émotions Faciales

[![Python](https://img.shields.io/badge/Python-3.11+-blue.svg)](https://www.python.org/)
[![FastAPI](https://img.shields.io/badge/FastAPI-0.100+-green.svg)](https://fastapi.tiangolo.com/)
[![TensorFlow](https://img.shields.io/badge/TensorFlow-2.x-orange.svg)](https://www.tensorflow.org/)
[![PostgreSQL](https://img.shields.io/badge/PostgreSQL-16-blue.svg)](https://www.postgresql.org/)
[![CI](https://github.com/manalfarouq/Detection-d-Emotions-Faciales-/actions/workflows/ci.yml/badge.svg)](https://github.com/manalfarouq/Detection-d-Emotions-Faciales-/actions/workflows/ci.yml)


Application d'IA en vision par ordinateur détectant les visages et prédisant les émotions via un modèle CNN (TensorFlow/Keras) et OpenCV. Intégrée à une API FastAPI connectée à PostgreSQL pour stocker et consulter les prédictions.

---

## Table des Matières

- [Contexte](#contexte)
- [Fonctionnalités](#fonctionnalités)
- [Architecture](#architecture)
- [Technologies](#technologies)
- [Installation](#installation)
- [Endpoints](#endpoints)
- [Performances](#performances)
- [Tests](#tests)
- [Limites et usage responsable](#limites-et-usage-responsable)

---

## Contexte

Ce projet permet d'analyser les émotions des utilisateurs à partir d'images faciales, utile pour :

- Tests produits 
- Applications interactives  
- Analyse comportementale  

**Objectifs principaux :**  

- Détecter automatiquement les visages dans une image  
- Prédire l'émotion parmi 7 classes : `angry`, `disgust`, `fear`, `happy`, `neutral`, `sad`, `surprise`  
- Stocker les résultats dans la base de données  
- Fournir une API performante et testée pour intégration rapide

---

## Fonctionnalités

- ✅ Détection de visages via **OpenCV + Haar Cascade**  
- ✅ Prédiction des émotions avec un **modèle CNN Keras**  
- ✅ Endpoints FastAPI pour **prédiction et historique**  
- ✅ Tests et pile Docker vérifiés à chaque pull request via **GitHub Actions**  
- ✅ **65,4 %** de bonnes réponses sur des images jamais vues ([détail](#métriques-globales))

---

## Architecture

<picture>
  <source media="(prefers-color-scheme: dark)" srcset="docs/architecture/container-dark.svg">
  <img src="docs/architecture/container-light.svg" alt="Le client envoie une image à l'API FastAPI. Haar Cascade trouve le plus grand visage, le CNN Keras reconnaît l'émotion, et la prédiction est enregistrée dans PostgreSQL, jamais l'image.">
</picture>

[Toutes les vues](docs/architecture/README.md) : conteneurs, entraînement et prédiction.

```text
Detection-d-Emotions-Faciales/
├── app/
│   ├── core/config.py     # variables d'environnement
│   ├── database.py        # connexion PostgreSQL
│   ├── main.py            # routes de l'API
│   ├── models.py          # table des prédictions
│   └── predict.py         # visage, puis émotion
├── models/                # CNN entraîné et détecteur de visages
├── notebooks/             # entraînement et essais
├── tests/
├── docs/adr/              # décisions techniques
├── Dockerfile
└── docker-compose.yml
```

Les choix importants sont expliqués dans [docs/adr](docs/adr).

## Technologies

| Domaine | Technologie | Usage |
|---------|-------------|-------|
| Gestion de projet | Poetry | Dépendances et environnement virtuel |
| API Web | FastAPI | Endpoints REST modernes et rapides |
| Serveur ASGI | Uvicorn | Exécution de l'API |
| Deep Learning | TensorFlow/Keras | Modèle CNN pour classification des émotions |
| Détection de visages | OpenCV + Haar Cascade | Localisation des visages dans l'image |
| Base de données | PostgreSQL + SQLAlchemy | Stockage des prédictions (jamais des images) |
| Validation | Pydantic | Schémas et validation des données |
| Tests | pytest | Tests du modèle et de l'API |
| CI/CD | GitHub Actions | Tests et pile Docker à chaque pull request |


## Installation

### Dataset

Vous pouvez télécharger le dataset utilisé depuis Kaggle :  
[Emotion Detection FER Dataset](https://www.kaggle.com/datasets/ananthu017/emotion-detection-fer/data)


### Avec Docker (recommandé)

```bash
git clone https://github.com/manalfarouq/Detection-d-Emotions-Faciales-.git
cd Detection-d-Emotions-Faciales-
cp .env.example .env          # puis changer PASSWORD
docker compose up --build
```

L'API répond sur http://localhost:8000 et sa documentation interactive sur http://localhost:8000/docs.

### Sans Docker

Il faut Python 3.11 ou 3.12, [Poetry](https://python-poetry.org) et une base PostgreSQL. Les valeurs de `.env` doivent correspondre à cette base.

```bash
poetry install
cp .env.example .env
poetry run uvicorn app.main:app --reload
```

Les tables sont créées au démarrage. Pour ouvrir les notebooks : `poetry install --with notebooks`.

### Variables d'environnement

| Variable | Rôle |
|----------|------|
| `USER_DB`, `PASSWORD` | Compte PostgreSQL |
| `HOST`, `PORT`, `DATABASE` | Adresse et nom de la base |
| `MAX_UPLOAD_MB` | Taille maximale d'une image, 5 Mo par défaut |

---

## Endpoints

| Méthode | Route | Description |
|---------|-------|-------------|
| `POST` | `/predict_emotion` | Envoyer une image, recevoir l'émotion |
| `GET` | `/history?limit=50` | Dernières prédictions, 200 au maximum |
| `GET` | `/health` | État de l'API et de la base |
| `GET` | `/` | Message de bienvenue |

```bash
curl -F "file=@photo.jpg" http://localhost:8000/predict_emotion
```

```json
{
  "id": 1,
  "emotion": "neutral",
  "confidence": 79.12,
  "date": "24/12/2026 02:08:38"
}
```

| Code | Raison |
|------|--------|
| 400 | Fichier illisible, ou autre format que JPEG et PNG |
| 404 | Aucun visage détecté |
| 413 | Image trop lourde |

---

## Performances

### **Métriques globales**

| Métrique                                      | Valeur     |
|-----------------------------------------------|------------|
| Accuracy sur 2 535 images jamais vues         | **65,4 %** |

**Pourquoi pas 93,2 % ?** C'est le score affiché par le notebook d'entraînement, et celui que ce README donnait avant. Une relecture a montré que 82 % des images de validation étaient aussi dans l'entraînement : deux copies du même jeu de données avaient été réunies. La précision, le rappel et le F1-score publiés avec ce score ont été retirés pour la même raison.

**Limite :** il n'y a pas de jeu de test séparé, et ces 2 535 images ont servi à choisir le modèle. Le score de 65,4 % reste donc un peu optimiste.

**Prochaine étape :** retirer les doublons, puis réentraîner avec un vrai jeu de test.

---

### **Temps de réponse**

| Étape | Médiane | P95 |
|-------|---------|-----|
| Détection du visage | 3,8 ms | 4,0 ms |
| Prédiction du CNN | 13,8 ms | 14,8 ms |
| Requête complète, avec PostgreSQL | 24,9 ms | 27,6 ms |

Mesuré le 24 décembre 2026 sur 60 requêtes successives, avec une image JPEG de 640 × 480 et sur processeur seul (4 cœurs, 2,3 GHz), sans le réseau. Appeler le CNN directement au lieu de `model.predict()` a divisé son temps par trois (de 41,7 à 13,8 ms).

---

## Tests

```bash
poetry run pytest --cov=app
poetry run ruff check app tests
```

11 tests couvrent 93 % du code de l'API, avec le vrai modèle et une base SQLite. La détection du visage est simulée dans ces tests, pour ne stocker aucune photo de personne dans le dépôt. La CI lance aussi l'image Docker avec PostgreSQL.

---

## Limites et usage responsable

- Le modèle se trompe environ une fois sur trois. Il ne doit servir à aucune décision concernant une personne.
- Une expression du visage n'est pas une émotion ressentie : le modèle classe une apparence.
- Les scores par âge, genre ou couleur de peau n'ont pas été mesurés.
- L'API n'a pas d'authentification : `/history` est lisible par toute personne qui y accède. À protéger avant une mise en ligne.
- L'image n'est jamais enregistrée. Seuls l'émotion, la confiance et la date le sont.

---

## Contribuer

Pour contribuer, voir [CONTRIBUTING.md](CONTRIBUTING.md). Pour signaler un problème de sécurité, voir [SECURITY.md](SECURITY.md).

## Licence

[MIT](LICENSE). Auteure : Manal Farouqi.
