# Contribuer

1. Ouvre d'abord une issue pour tout changement plus grand qu'une petite correction.
2. Crée une branche depuis `main` : `feat/...`, `fix/...` ou `docs/...`.
3. Lance les vérifications ci-dessous, puis ouvre une pull request qui dit ce qui change et pourquoi.

```bash
poetry install --no-root
poetry run ruff check app tests
poetry run pytest --cov=app --cov-fail-under=85
```

## Règles

- Les messages de commit suivent [Conventional Commits](https://www.conventionalcommits.org/fr) : `fix(api): ...`.
- Une correction de bug vient avec un test qui échoue sans elle.
- Les tests n'utilisent ni clé d'API ni réseau.
- Un nouveau modèle vient avec son score sur des images absentes de l'entraînement.
- Aucune photo de personne dans le dépôt.
- Ne publie jamais de fichier `.env`.
