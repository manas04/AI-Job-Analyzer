import os
from dotenv import load_dotenv
load_dotenv()
OPEN_API_KEY = os.getenv("OPENAI_API_KEY")
MODEL_NAME = os.getenv("OPENAI_MODEL", "gpt-5")
GOOGLE_SHEET_ID = os.getenv("GOOGLE_SHEET_ID")
