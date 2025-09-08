from pydantic_settings import BaseSettings

class Settings(BaseSettings):
    db_type: str
    db_path: str

    class Config:
        env_file = ".env"

settings = Settings()