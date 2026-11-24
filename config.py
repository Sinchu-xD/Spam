import os
from pathlib import Path

# Base Directory
BASE_DIR = Path(__file__).parent.resolve()
DATA_DIR = BASE_DIR / "data"
DATA_DIR.mkdir(exist_ok=True)

# ----------------- TELEGRAM API CONFIGURATION ----------------- #
# Telegram API ID & Hash from https://my.telegram.org
API_ID = int(os.getenv("API_ID", "24855584"))
API_HASH = os.getenv("API_HASH", "7709ffb9c445694cbe8d20395669e4f5")

# Controller Bot Token from @BotFather
BOT_TOKEN = os.getenv("BOT_TOKEN", "YOUR_BOT_TOKEN_HERE")

# Owner User ID (numeric Telegram ID)
OWNER_ID = int(os.getenv("OWNER_ID", "6071470438"))

# Default Broadcast Delay in seconds (Anti-Flood / Anti-Spam protection)
DEFAULT_DELAY = float(os.getenv("DEFAULT_DELAY", "2.0"))

# Database path
DB_PATH = DATA_DIR / "bot_database.db"

# Maximum concurrent accounts allowed
MAX_ACCOUNTS = int(os.getenv("MAX_ACCOUNTS", "50"))
