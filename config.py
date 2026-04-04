"""
Configuration Management
Loads and validates environment variables using pydantic-settings
"""
from pydantic_settings import BaseSettings
from functools import lru_cache


class Settings(BaseSettings):
    """
    Application settings loaded from environment variables.
    All sensitive data (tokens) must be set in .env file - never hardcoded.
    """
    GITHUB_TOKEN: str
    GITHUB_API_BASE_URL: str = "https://api.github.com"
    APP_TITLE: str = "GitHub Cloud Connector"
    APP_VERSION: str = "1.0.0"

    model_config = {
        "env_file": ".env",
        "env_file_encoding": "utf-8"
    }

    def validate_token(self) -> None:
        """Ensure GitHub token is not empty or placeholder"""
        if not self.GITHUB_TOKEN or self.GITHUB_TOKEN == "your_github_token_here":
            raise ValueError(
                "GITHUB_TOKEN is not configured. "
                "Please set a valid Personal Access Token in your .env file."
            )


@lru_cache()
def get_settings() -> Settings:
    """
    Returns cached settings instance.
    Using lru_cache ensures settings are loaded only once.
    """
    return Settings()


# Global settings instance
settings = get_settings()