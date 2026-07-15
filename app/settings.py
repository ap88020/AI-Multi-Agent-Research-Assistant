from pydantic_settings import BaseSettings, SettingsConfigDict

class Settings(BaseSettings):
    # Mistral AI
    MISTRAL_API_KEY: str

    # Model Configureation
    MODEL_NAME:str = "mistral-small-latest"

    # Logging 
    LOG_LEVEL:str = "INFO"

    model_config = SettingsConfigDict(
        env_file=".env",
        extra="ignore"
    )


settings = Settings()