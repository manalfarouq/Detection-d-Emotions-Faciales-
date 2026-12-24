# API de classification d'expressions du visage

[![CI](https://github.com/manalfarouq/Detection-d-Emotions-Faciales-/actions/workflows/ci.yml/badge.svg)](https://github.com/manalfarouq/Detection-d-Emotions-Faciales-/actions/workflows/ci.yml)
[![Python 3.11+](https://img.shields.io/badge/Python-3.11+-3776AB)](https://www.python.org/)
[![Licence MIT](https://img.shields.io/badge/licence-MIT-4F5B6B)](LICENSE)

**Classer des expressions sur des centaines de photos à la main est long. Cette API trouve le visage, classe son expression parmi sept et garde le résultat, jamais l'image.**

Une expression du visage n'est pas une émotion ressentie : le modèle classe une apparence, et se trompe environ une fois sur trois.

<picture>
  <source media="(prefers-color-scheme: dark)" srcset="docs/assets/workflow-dark.svg">
  <img src="docs/assets/workflow-light.svg" alt="Animation : l'image arrive, Haar Cascade trouve le plus grand visage, il est recadré en 48 par 48 pixels gris, le CNN classe l'expression et le résultat est enregistré sans l'image.">
</picture>

## Vue d'ensemble

- **Détecter** le plus grand visage avec OpenCV (Haar Cascade).
- **Classer** l'expression avec un CNN Keras : `angry`, `disgust`, `fear`, `happy`, `neutral`, `sad` ou `surprise`.
- **Garder** l'expression, la confiance et la date dans PostgreSQL.

## Démonstration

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

| Méthode | Route | Description |
|---|---|---|
| `POST` | `/predict_emotion` | Envoyer une image JPEG ou PNG |
| `GET` | `/history?limit=50` | Dernières prédictions, 200 au maximum |
| `GET` | `/health` | État de l'API et de la base |

Une image illisible donne une erreur 400, une image sans visage 404, une image trop lourde 413.

## Architecture

<picture>
  <source media="(prefers-color-scheme: dark)" srcset="docs/architecture/container-dark.svg">
  <img src="docs/architecture/container-light.svg" alt="Le client envoie une image à l'API FastAPI. Haar Cascade trouve le plus grand visage, le CNN Keras reconnaît l'émotion, et la prédiction est enregistrée dans PostgreSQL, jamais l'image.">
</picture>

[Toutes les vues](docs/architecture/README.md) : conteneurs, entraînement et prédiction.

## Démarrage rapide

Il faut Docker.

```bash
git clone https://github.com/manalfarouq/Detection-d-Emotions-Faciales-.git
cd Detection-d-Emotions-Faciales-
cp .env.example .env      # puis changer PASSWORD
docker compose up --build
```

L'API et sa documentation interactive sont sur http://localhost:8000/docs. [Sans Docker, variables et notebooks](docs/utilisation.md).

## Résultats

<picture>
  <source media="(prefers-color-scheme: dark)" srcset="docs/assets/resultats-dark.svg">
  <img src="docs/assets/resultats-light.svg" alt="65,4 % de bonnes réponses sur les images absentes de l'entraînement, 93,2 % quand les doublons sont comptés.">
</picture>

Le notebook affiche 93,2 % parce que 82 % de ses images de validation étaient aussi dans l'entraînement. Le score de 65,4 % reste un peu optimiste : ces images ont servi à choisir le modèle. [Fiche du modèle](docs/model-card.md) · [Fiche des données](docs/data-card.md)

| Étape | Médiane | P95 |
|-------|---------|-----|
| Détection du visage | 3,8 ms | 4,0 ms |
| Prédiction du CNN | 13,8 ms | 14,8 ms |
| Requête complète, avec PostgreSQL | 24,9 ms | 27,6 ms |

Mesuré le 24 décembre 2026 sur 60 requêtes successives, avec une image JPEG de 640 × 480 et sur processeur seul (4 cœurs, 2,3 GHz), sans le réseau.

## Décisions techniques

| Décision | Pourquoi |
|---|---|
| [Publier 65,4 % et non 93,2 %](docs/adr/0001-score-mesure-sans-fuite.md) | Le premier score comptait des images déjà vues |
| [Haar Cascade en production](docs/adr/0002-haar-cascade-en-production.md) | Moins de 1 Mo, sans dépendance de plus |

## Tests et qualité

```bash
poetry run pytest --cov=app
poetry run ruff check app tests
```

11 tests couvrent 93 % de l'API, avec le vrai modèle et une base SQLite. La détection du visage y est simulée, pour ne garder aucune photo de personne dans le dépôt. La CI lance aussi l'image Docker avec PostgreSQL.

## Limites et usage responsable

- Ce modèle ne doit servir à aucune décision concernant une personne.
- Les scores par âge, genre ou couleur de peau n'ont pas été mesurés.
- Un visage de profil ou masqué peut être manqué.
- `/history` est lisible par toute personne qui accède à l'API. À protéger avant une mise en ligne.

## Documentation

[Guide d'utilisation](docs/utilisation.md) · [Architecture](docs/architecture/README.md) · [Changements](CHANGELOG.md) · [Contribuer](CONTRIBUTING.md) · [Sécurité](SECURITY.md)

## Licence

[MIT](LICENSE), Manal Farouqi.
