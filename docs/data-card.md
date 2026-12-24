# Fiche des données

| | |
|---|---|
| Origine | [Emotion Detection FER](https://www.kaggle.com/datasets/ananthu017/emotion-detection-fer/data), sur Kaggle |
| Format | Visages de 48 × 48 pixels en niveaux de gris, un dossier par expression |
| Entraînement | 57 530 fichiers |
| Validation | 14 244 fichiers |
| Dans ce dépôt | Non |

## Problème connu

Deux copies du même jeu de données avaient été réunies : 82 % des images de validation sont aussi dans l'entraînement. Le score publié porte sur les 2 535 images de validation qui n'y sont pas. [La décision](adr/0001-score-mesure-sans-fuite.md).

## Limites

- La répartition par âge, genre ou origine n'est pas décrite.
- Les étiquettes jugent une apparence, pas ce que la personne ressent.
- La licence du jeu de données est celle indiquée sur Kaggle, à vérifier avant tout autre usage.

L'API n'enregistre aucune image envoyée.
