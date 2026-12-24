"""Réglages de test : base SQLite en mémoire, vrai modèle CNN."""
import os

os.environ.update(
    USER_DB="test", PASSWORD="test", HOST="localhost", PORT="5432", DATABASE="test"
)

import pytest  # noqa: E402
from fastapi.testclient import TestClient  # noqa: E402
from sqlalchemy import create_engine  # noqa: E402
from sqlalchemy.orm import sessionmaker  # noqa: E402
from sqlalchemy.pool import StaticPool  # noqa: E402

from app import main  # noqa: E402
from app.database import get_db  # noqa: E402


@pytest.fixture
def client(monkeypatch):
    engine = create_engine(
        "sqlite://", connect_args={"check_same_thread": False}, poolclass=StaticPool
    )
    session = sessionmaker(bind=engine)

    def base_de_test():
        with session() as db:
            yield db

    monkeypatch.setattr(main, "engine", engine)
    main.app.dependency_overrides[get_db] = base_de_test
    with TestClient(main.app) as test_client:
        yield test_client
    main.app.dependency_overrides.clear()
    engine.dispose()
