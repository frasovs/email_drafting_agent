import os
from dataclasses import dataclass

from dotenv import load_dotenv


@dataclass
class Settings:
    groq_api_key: str
    groq_model: str


def get_settings() -> Settings:
    """Load settings from the project's .env file or environment variables."""
    load_dotenv()

    api_key = os.getenv("GROQ_API_KEY", "").strip()
    model = os.getenv("GROQ_MODEL", "").strip()

    if not api_key :
        raise ValueError(
            "GROQ_API_KEY is missing. Copy .env.example to .env and add your API key."
        )

    if not model :
        raise ValueError(
            "GROQ_MODEL is missing. Add a model ID currently available in your Groq Console."
        )

    return Settings(groq_api_key=api_key, groq_model=model)
