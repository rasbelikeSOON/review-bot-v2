import os
from dotenv import load_dotenv

load_dotenv()

GITHUB_WEBHOOK_SECRET = os.getenv("GITHUB_WEBHOOK_SECRET")
GITHUB_TOKEN = os.getenv("GITHUB_TOKEN")
GROQ_API_KEY = os.getenv("GROQ_API_KEY")

if not all([GITHUB_WEBHOOK_SECRET, GITHUB_TOKEN, GROQ_API_KEY]):
    raise ValueError("Missing required environment variables. Check your .env file.")