from pydantic_settings import BaseSettings, SettingsConfigDict

class Settings(BaseSettings):
    server: str
    database: str
    username: str
    password: str
    driver: str

    model_config = SettingsConfigDict(env_file=".env")