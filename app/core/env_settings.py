from pydantic_settings import BaseSettings, SettingsConfigDict


class ENVSettings(BaseSettings):
    model_config = SettingsConfigDict(
        env_file=".env",  # we will store JWT_SECRET in a .env file
        env_file_encoding="utf-8",
        extra="ignore",
    )

    DATABASE_URL: str
    JWT_SECRET: str
    ALGORITHM: str = "HS256"
    ACCESS_TOKEN_EXPIRE_MINUTES: int = 60  # 1 hour default


env_settings = ENVSettings()  # type: ignore
