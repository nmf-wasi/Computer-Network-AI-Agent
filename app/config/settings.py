from pydantic_settings import BaseSettings, SettingsConfigDict


class Settings(BaseSettings):
    """THis class works as setting and import env files"""

    model_config = SettingsConfigDict(env_file=".env", extra="ignore")
    DATABASE_URL: str
    SECRET_KEY: str
    ALGORITHM: str
    ACCESS_TOKEN_EXPIRE_MINUTES: int = 15
    REFRESH_TOKEN_EXPIRE_DAYS: int = 7
    REDIS_HOST: str = "localhost"
    TEST_DATABASE_URL: str | None = None


settings = Settings()
