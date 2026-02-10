import os
from google import genai
from dotenv import load_dotenv

load_dotenv()

client = genai.Client(api_key=os.getenv("GEMINI_API_KEY"))

for model in client.models.list():
    # Filter for models that likely support bidiGenerateContent
    if "flash" in model.name.lower() or "2.0" in model.name or "1.5" in model.name:
        print(f"Name: {model.name}")
