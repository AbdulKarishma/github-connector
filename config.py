"""
Configuration file for GitHub Connector
Loads environment variables and provides settings
"""
import os
from dotenv import load_dotenv

# Load environment variables from .env file
load_dotenv()


class Settings:
    """Application settings loaded from environment variables"""
    
    # GitHub API Configuration
    GITHUB_TOKEN: str = os.getenv("GITHUB_TOKEN", "")
    GITHUB_API_BASE_URL: str = "https://api.github.com"
    
    # Optional: Default GitHub username
    GITHUB_USERNAME: str = os.getenv("GITHUB_USERNAME", "")
    
    def validate(self):
        """Check if required settings are present"""
        if not self.GITHUB_TOKEN:
            raise ValueError(
                "GITHUB_TOKEN not found! Please set it in .env file"
            )
        if self.GITHUB_TOKEN == "your_github_token_here":
            raise ValueError(
                "Please replace 'your_github_token_here' with your actual GitHub token in .env file"
            )


# Create a global settings instance
settings = Settings()
