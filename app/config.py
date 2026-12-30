import os

from dotenv import load_dotenv

load_dotenv()

MODEL_NAME = os.getenv("MODEL_NAME", "google:gemini-3.8-flash")


def check_api_key() -> None:
    if not os.getenv("GOOGLE_API_KEY"):
        raise SystemExit("Error: add your GOOGLE_API_KEY to the .env file.")