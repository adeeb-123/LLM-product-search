from pydantic_settings import BaseSettings

class Settings(BaseSettings):
    APP_NAME: str = "LLM Product Search"
    ENV: str = "development"

    DATABASE_URL: str
    REDIS_URL: str

    OPENAI_API_KEY: str

    class Config:
        env_file = ".env"

settings = Settings()
