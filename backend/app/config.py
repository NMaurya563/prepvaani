from pathlib import Path
from pydantic_settings import BaseSettings, SettingsConfigDict
class Settings(BaseSettings):
    database_url: str = 'sqlite:///' + str(Path(__file__).resolve().parents[1] / 'placement.db')
    ollama_url: str = 'http://127.0.0.1:11434'
    ollama_model: str = 'qwen2.5:1.5b'
    ollama_context: int = 4096
    ollama_predict: int = 700
    allowed_origin: str = 'http://127.0.0.1:5173'
    cookie_secure: bool = False
    model_config = SettingsConfigDict(env_file=Path(__file__).resolve().parents[1] / '.env', extra='ignore')
settings = Settings()
