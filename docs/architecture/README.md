# Architecture

| Vue | Question |
|---|---|
| [Conteneurs](#conteneurs) | De quoi le système est-il fait ? |
| [Entraînement et prédiction](#entraînement-et-prédiction) | Que devient une image ? |

Contour violet : modèles. Bleu : services. Vert : données.

## Conteneurs

<picture>
  <source media="(prefers-color-scheme: dark)" srcset="container-dark.svg">
  <img src="container-light.svg" alt="Le client envoie une image à l'API FastAPI. Haar Cascade trouve le plus grand visage, le CNN Keras reconnaît l'émotion, et la prédiction est enregistrée dans PostgreSQL, jamais l'image.">
</picture>

Le détecteur et le classifieur sont chargés dans le processus de l'API.

## Entraînement et prédiction

<picture>
  <source media="(prefers-color-scheme: dark)" srcset="pipeline-dark.svg">
  <img src="pipeline-light.svg" alt="Entraînement hors ligne : images FER, préparation en 48 sur 48, CNN à quatre convolutions, mesure à 65,4 %. Prédiction : décodage, détection du visage, même préparation, émotion et confiance, enregistrement.">
</picture>

Les deux chemins préparent l'image de la même façon : 48 × 48, en gris, entre 0 et 1.

## Décisions techniques

- [Publier 65,4 % et non 93,2 %](../adr/0001-score-mesure-sans-fuite.md)
- [Haar Cascade pour détecter les visages](../adr/0002-haar-cascade-en-production.md)

## Modifier un schéma

Les sources sont les fichiers `.d2`. Après une modification, lancer `./render.sh` ([D2](https://d2lang.com) 0.7). Icônes : [Lucide](https://lucide.dev) (ISC) et [Simple Icons](https://simpleicons.org) (CC0).
