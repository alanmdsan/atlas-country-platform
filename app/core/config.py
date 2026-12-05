from pydantic_settings import BaseSettings, SettingsConfigDict

class Settings(BaseSettings):
    rest_countries_base_url: str
    rest_countries_api_key: str
    database_url: str

    model_config = SettingsConfigDict(
        env_file=".env",
        env_file_encoding="utf-8",
    )

settings = Settings()