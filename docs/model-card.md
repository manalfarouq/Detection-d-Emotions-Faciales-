# Fiche du modèle : expression d'un visage

| | |
|---|---|
| Type | CNN Keras : 4 convolutions, 2 couches denses, 7 sorties |
| Entrée | Visage de 48 × 48 pixels, en niveaux de gris, valeurs de 0 à 1 |
| Sortie | `angry`, `disgust`, `fear`, `happy`, `neutral`, `sad`, `surprise`, avec une confiance |
| Fichier | `models/facial_detection_model.keras` |
| Code | [train_cnn.ipynb](../notebooks/train_cnn.ipynb) |

## Usage prévu

Apprendre et démontrer. **À ne pas utiliser** pour recruter, surveiller, noter, soigner ou juger une personne.

## Résultats

| | Bonnes réponses |
|---|---|
| **2 535 images absentes de l'entraînement** | **65,4 %** |
| Toutes les images de validation, doublons compris | 93,2 % |

Prédiction seule : 13,8 ms (p95 14,8 ms), sur 4 cœurs à 2,3 GHz. L'appel direct du CNN au lieu de `model.predict()` a divisé ce temps par trois.

## Limites

- Il n'y a pas de jeu de test séparé : le score reste un peu optimiste.
- Précision et rappel par expression ne sont pas publiés, car ils avaient été calculés avec les doublons.
- Les écarts selon l'âge, le genre ou la couleur de peau sont inconnus.
- La confiance n'a pas été calibrée : 79 % ne veut pas dire 79 chances sur 100.

## Prochaine étape

Retirer les doublons avant la séparation, réentraîner, et garder un jeu de test jamais utilisé.
