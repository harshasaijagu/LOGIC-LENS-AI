import os

DEFAULT_ALLOWED_ORIGINS = ["http://localhost:3000"]
DEFAULT_MODEL_NAME = "gpt-3.5-turbo"


def get_openai_api_key() -> str:
    api_key = os.getenv("OPENAI_API_KEY", "").strip()
    if not api_key:
        raise ValueError("OPENAI_API_KEY is not set. Add it to your environment.")
    return api_key
