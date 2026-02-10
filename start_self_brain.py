import sys
import os
from dotenv import load_dotenv

# Ensure the root directory is in sys.path
sys.path.append(os.path.dirname(os.path.abspath(__file__)))

from self_brain.telegram_bot import run_bot

if __name__ == "__main__":
    load_dotenv()
    
    # Check if required env vars are present
    if not os.getenv("TELEGRAM_BOT_TOKEN"):
        print("Error: TELEGRAM_BOT_TOKEN not found in .env")
        sys.exit(1)
        
    if not os.getenv("AUTHORIZED_USER_ID"):
        print("Warning: AUTHORIZED_USER_ID not found in .env. The bot might not be secure.")

    run_bot()
