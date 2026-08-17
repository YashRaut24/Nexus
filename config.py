import os
from dotenv import load_dotenv

load_dotenv()

GROQ_API_KEY = os.getenv("GROQ_API_KEY")
MODEL_NAME = "llama-3.1-8b-instant"
BACKEND_PORT = int(os.getenv("PORT", 8002))

if not GROQ_API_KEY:
    raise ValueError("GROQ_API_KEY is missing in .env file")