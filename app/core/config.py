from pathlib import Path
from pydantic_settings import BaseSettings, SettingsConfigDict

ROOT = Path(__file__).resolve().parents[2]

class Settings(BaseSettings):
    model_path: str = str(ROOT / "weights" / "best.pt")
    max_upload_mb: int = 15
    confidence_threshold: float = 0.25
    image_size: int = 640
    cors_origins_raw: str = "http://localhost:3000,http://127.0.0.1:3000"
    model_config = SettingsConfigDict(env_file=".env", extra="ignore")

    @property
    def cors_origins(self):
        return [v.strip() for v in self.cors_origins_raw.split(",") if v.strip()]

settings = Settings()
