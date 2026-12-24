"""Configuration lue dans les variables d'environnement ou le fichier .env."""
from pathlib import Path
from urllib.parse import quote_plus

from pydantic_settings import BaseSettings, SettingsConfigDict

RACINE = Path(__file__).resolve().parents[2]


class Settings(BaseSettings):
    USER_DB: str
    PASSWORD: str
    HOST: str
    PORT: int
    DATABASE: str

    MODEL_PATH: Path = RACINE / "models" / "facial_detection_model.keras"
    CASCADE_PATH: Path = RACINE / "models" / "haarcascade_frontalface_default.xml"
    MAX_UPLOAD_MB: int = 5

    model_config = SettingsConfigDict(env_file=RACINE / ".env", extra="ignore")

    @property
    def DATABASE_URL(self) -> str:
        # quote_plus : un mot de passe contenant « @ » ou « / » casserait l'adresse
        return (
            f"postgresql+psycopg2://{quote_plus(self.USER_DB)}:{quote_plus(self.PASSWORD)}"
            f"@{self.HOST}:{self.PORT}/{self.DATABASE}"
        )


settings = Settings()
