import os
from dotenv import load_dotenv

load_dotenv()

# Gmail Configuration
GMAIL_USER = os.getenv("GMAIL_USER")
GMAIL_PASSWORD = os.getenv("GMAIL_PASSWORD")
GMAIL_IMAP_SERVER = "imap.gmail.com"
GMAIL_IMAP_PORT = 993

# Google Sheets
GOOGLE_SHEET_ID = os.getenv("GOOGLE_SHEET_ID")
GOOGLE_SHEET_NAME = os.getenv("GOOGLE_SHEET_NAME", "Pagos")

# Search Keywords
SEARCH_KEYWORDS = os.getenv("SEARCH_KEYWORDS", "YAPE,BCP,Tarjeta").split(",")

# Search days (how far back to look)
SEARCH_DAYS = int(os.getenv("SEARCH_DAYS", "7"))

# Logging
LOG_LEVEL = os.getenv("LOG_LEVEL", "INFO")
LOG_FILE = os.getenv("LOG_FILE", "logs/payment_tracker.log")

# Ensure directories exist
os.makedirs(os.path.dirname(LOG_FILE) or "logs", exist_ok=True)
