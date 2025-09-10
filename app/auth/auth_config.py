from pydantic_settings import BaseSettings, SettingsConfigDict

class AuthConfig(BaseSettings):
    model_config = SettingsConfigDict(
        env_file=".env",   # we will store JWT_SECRET in a .env file
        env_file_encoding="utf-8",
        extra="ignore",
    )

    # Run `openssl rand -hex 32` to generate a secure secret and put in .env
    JWT_SECRET: str = "supersecret"  # fallback for dev
    JWT_ALG: str = "HS256"

    # Access token expiry (in minutes)
    ACCESS_TOKEN_EXP_IN_MIN: int = 60 * 24  # 1 day

auth_config = AuthConfig()
