from pydantic_settings import BaseSettings, SettingsConfigDict


class Settings(BaseSettings):
    app_name: str
    app_version: str
    database_url: str
    test_database_url: str
    secret_key: str
    algorithm: str
    access_token_expire_minutes: int
    testing: bool = False
    redis_url: str
    debug: bool = False
    

    model_config = SettingsConfigDict(env_file=".env")


settings = Settings()
