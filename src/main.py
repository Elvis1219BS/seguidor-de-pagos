#!/usr/bin/env python3
"""
Payment Tracker - Main Script
Reads BCP email notifications and writes payments to Google Sheets
"""

import logging
import sys
from pathlib import Path

# Add parent directory to path
sys.path.insert(0, str(Path(__file__).parent.parent))

from src.config import (
    GMAIL_USER, GMAIL_PASSWORD, GMAIL_IMAP_SERVER, GMAIL_IMAP_PORT,
    GOOGLE_SHEET_ID, GOOGLE_SHEET_NAME, SEARCH_KEYWORDS, LOG_LEVEL, LOG_FILE,
    SEARCH_DAYS
)
from src.gmail_client import GmailClient
from src.payment_parser import PaymentParser
from src.categorizer import Categorizer
from src.sheets_client import SheetsClient

# Configure logging
logging.basicConfig(
    level=getattr(logging, LOG_LEVEL),
    format='%(asctime)s - %(name)s - %(levelname)s - %(message)s',
    handlers=[
        logging.FileHandler(LOG_FILE),
        logging.StreamHandler()
    ]
)
logger = logging.getLogger(__name__)

def payment_key(fecha, monto, concepto) -> str:
    return f"{fecha}_{float(monto):.2f}_{str(concepto).strip()}"

def validate_config() -> bool:
    """Validate required configuration"""
    if not GMAIL_USER or not GMAIL_PASSWORD:
        logger.error("❌ Missing GMAIL_USER or GMAIL_PASSWORD in .env")
        return False

    if not GOOGLE_SHEET_ID:
        logger.error("❌ Missing GOOGLE_SHEET_ID in .env")
        return False

    return True

def main():
    """Main execution flow"""
    logger.info("=" * 60)
    logger.info("🚀 Payment Tracker Started")
    logger.info("=" * 60)

    # Validate config
    if not validate_config():
        logger.error("Configuration validation failed")
        return False

    # Initialize Gmail client
    gmail = GmailClient(GMAIL_USER, GMAIL_PASSWORD, GMAIL_IMAP_SERVER, GMAIL_IMAP_PORT)
    if not gmail.connect():
        logger.error("Failed to connect to Gmail")
        return False

    # Initialize Sheets client
    sheets = SheetsClient(GOOGLE_SHEET_ID, GOOGLE_SHEET_NAME)
    if not sheets.authenticate():
        logger.error("Failed to authenticate with Google Sheets")
        gmail.disconnect()
        return False

    # Create headers if needed
    sheets.create_headers_if_needed()

    # Get existing payments for deduplication
    existing_payments = sheets.get_existing_payments()
    existing_hashes = set()

    for row in existing_payments[1:]:  # Skip header
        if len(row) >= 4:
            try:
                existing_hashes.add(payment_key(row[0], row[1], row[3]))
            except (TypeError, ValueError):
                continue

    logger.info(f"Found {len(existing_hashes)} existing payments")

    # Search for emails
    logger.info(f"Searching for emails with keywords: {SEARCH_KEYWORDS}")
    emails = gmail.get_recent_emails(SEARCH_KEYWORDS, days=SEARCH_DAYS)
    logger.info(f"Found {len(emails)} recent emails (last {SEARCH_DAYS} days)")

    # Process emails
    new_payments = []
    for email_data in emails:
        logger.debug(f"Processing email: {email_data['subject'][:50]}...")

        # Parse payment
        payment = PaymentParser.parse_email(email_data['body'], email_data['subject'])

        if not payment:
            logger.debug("Not a payment notification, skipping")
            continue

        # Categorize
        payment = Categorizer.categorize(payment)

        # Check for duplicates
        hash_key = payment_key(payment['fecha'], payment['monto'], payment['concepto'])
        if hash_key in existing_hashes:
            logger.debug(f"Already in sheet: {payment['concepto']} - S/ {payment['monto']}")
            continue

        existing_hashes.add(hash_key)
        new_payments.append(payment)
        logger.info(f"✅ Parsed payment: {payment['concepto']} - S/ {payment['monto']} ({payment['categoria']})")

    # Write to Sheets
    logger.info(f"Writing {len(new_payments)} new payments to Sheets...")
    success_count = 0

    for payment in new_payments:
        if sheets.append_payment(payment):
            success_count += 1

    # Cleanup
    gmail.disconnect()

    # Summary
    logger.info("=" * 60)
    logger.info(f"✅ Process completed: {success_count}/{len(new_payments)} payments written")
    logger.info("=" * 60)

    return success_count == len(new_payments)

if __name__ == "__main__":
    try:
        success = main()
        sys.exit(0 if success else 1)
    except Exception as e:
        logger.error(f"Unexpected error: {e}", exc_info=True)
        sys.exit(1)
