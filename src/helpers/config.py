from pydantic_settings import BaseSettings, Field

class Settings(BaseSettings):

    APP_NAME: str = Field("Mini RAG", env="APP_NAME")
    APP_VERSION: str = Field("0.1.0", env="APP_VERSION")

    FILE_ALLOWED_EXTENSIONS: list[str]
    FILE_MAX_SIZE_MB: int
    

    class Config:
        env_file = ".env"

def get_settings() -> Settings:
    return Settings()