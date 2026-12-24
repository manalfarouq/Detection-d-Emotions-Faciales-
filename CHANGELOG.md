# Changelog

Format : [Keep a Changelog](https://keepachangelog.com/fr/1.1.0/). Versions : [SemVer](https://semver.org/lang/fr/).

## Non publié

### Modifié
- README plus court : schéma animé, graphique des résultats, sans emojis. Le détail est dans `docs/utilisation.md`.
- Schémas d'architecture : textes plus grands, modèles indiqués comme composants de l'API.
- Le projet parle d'expressions du visage, et non d'émotions ressenties.

### Ajouté
- Fiche du modèle et fiche des données.
- Modèles d'issue et de pull request, mise à jour mensuelle des actions GitHub.
- Schémas d'architecture (D2), guide de contribution et politique de sécurité.

## [1.0.0] (2026-12-24)

### Ajouté
- Route `/health`, journal des requêtes avec leur durée, image Docker et `docker-compose.yml`.
- Tests de l'API et du prétraitement, et test de la pile Docker dans la CI.
- Licence MIT et décisions techniques (`docs/adr`).

### Modifié
- Le plus grand visage est analysé, et non plus le premier renvoyé par OpenCV.
- L'image est décodée en mémoire : plus aucun fichier temporaire.
- `/history` renvoie 50 résultats par défaut, 200 au maximum.
- Le modèle et le détecteur de visages sont dans `models/`.
- Les bibliothèques d'entraînement sont optionnelles (`poetry install --with notebooks`).

### Corrigé
- Un `.env` contenant une variable inconnue empêchait l'API de démarrer.
- Un mot de passe contenant `@` ou `/` cassait l'adresse de la base.

### Sécurité
- Images limitées à 5 Mo. Le nom du fichier envoyé n'est plus utilisé.
