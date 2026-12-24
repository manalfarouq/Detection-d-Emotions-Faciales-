# 1. Publier 65,4 % et non 93,2 %

- Statut : accepté
- Date : décembre 2026

## Contexte
Le notebook d'entraînement affiche 93,2 % sur la validation. Une comparaison des images a montré que 82 % des images de validation étaient aussi dans l'entraînement : deux copies du même jeu de données avaient été réunies.

## Alternatives
- Garder 93,2 % : le chiffre est faux pour des images nouvelles.
- Réentraîner avant de publier un score : mieux, mais l'ancien score resterait en ligne en attendant.

## Décision
Publier le score mesuré sur les 2 535 images de validation absentes de l'entraînement : 65,4 %.

## Conséquences
- Le score reste un peu optimiste : ces images ont servi à choisir le modèle.
- Le prochain entraînement doit retirer les doublons avant la séparation, puis garder un jeu de test jamais utilisé.
