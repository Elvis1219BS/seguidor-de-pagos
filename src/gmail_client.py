import imaplib
import email
import html
import re
from email.header import decode_header, make_header
from typing import List, Tuple, Optional
from datetime import datetime, timedelta
import logging

logger = logging.getLogger(__name__)


def html_to_text(raw: str) -> str:
    raw = re.sub(r'(?is)<(style|script).*?</\1>', ' ', raw)
    text = html.unescape(re.sub(r'<[^>]+>', ' ', raw))
    text = text.replace('​', '')
    text = re.sub(r'[ \t\xa0]+', ' ', text)
    return re.sub(r'\s*\n\s*', '\n', text).strip()

class GmailClient:
    """IMAP client for Gmail access"""

    def __init__(self, email_user: str, email_password: str, imap_server: str = "imap.gmail.com", imap_port: int = 993):
        self.email_user = email_user
        self.email_password = email_password
        self.imap_server = imap_server
        self.imap_port = imap_port
        self.connection = None

    def connect(self) -> bool:
        """Connect to Gmail IMAP server"""
        try:
            self.connection = imaplib.IMAP4_SSL(self.imap_server, self.imap_port)
            self.connection.login(self.email_user, self.email_password)
            logger.info(f"✅ Connected to Gmail as {self.email_user}")
            return True
        except imaplib.IMAP4.error as e:
            logger.error(f"❌ Failed to connect to Gmail: {e}")
            return False

    def disconnect(self):
        """Disconnect from Gmail"""
        if self.connection:
            try:
                self.connection.close()
            except:
                self.connection.logout()
            logger.info("Disconnected from Gmail")

    def search_emails(self, keywords: List[str], days: int = 7) -> List[int]:
        """
        Search for emails with keywords from last N days
        Returns list of email IDs
        """
        if not self.connection:
            logger.error("Not connected to Gmail")
            return []

        try:
            self.connection.select("INBOX")

            # Calculate date for IMAP search
            search_date = (datetime.now() - timedelta(days=days)).strftime("%d-%b-%Y")

            # Try searching from BCP domain
            status, messages = self.connection.search(None, 'SINCE', search_date, 'FROM', 'notificacionesbcp.com.pe')

            if status != "OK" or not messages[0]:
                logger.warning(f"No emails from notificacionesbcp.com.pe, trying alternative...")
                status, messages = self.connection.search(None, 'SINCE', search_date, 'FROM', 'bcp.com.pe')

            if status != "OK" or not messages[0]:
                logger.warning("No emails found from BCP domain")
                return []

            email_ids = [int(eid) for eid in messages[0].split()]
            logger.info(f"Found {len(email_ids)} emails from last {days} days")
            return email_ids

        except Exception as e:
            logger.error(f"Error searching emails: {e}")
            return []

    def get_email_body(self, email_id: int) -> Tuple[str, str]:
        """
        Fetch email body and subject
        Returns (subject, body)
        """
        try:
            status, msg_data = self.connection.fetch(str(email_id), "(RFC822)")

            if status != "OK":
                return "", ""

            msg = email.message_from_bytes(msg_data[0][1])

            subject = str(make_header(decode_header(msg.get("Subject", ""))))

            plain, html_body = "", ""
            for part in msg.walk():
                ctype = part.get_content_type()
                if ctype not in ("text/plain", "text/html"):
                    continue
                payload = part.get_payload(decode=True) or b""
                text = payload.decode(part.get_content_charset() or "utf-8", errors="ignore")
                if ctype == "text/plain" and not plain:
                    plain = text
                elif ctype == "text/html" and not html_body:
                    html_body = text

            # BCP notifications are HTML-only
            body = plain or html_to_text(html_body)
            return subject, body

        except Exception as e:
            logger.error(f"Error fetching email {email_id}: {e}")
            return "", ""

    def get_recent_emails(self, keywords: List[str], days: int = 7) -> List[dict]:
        """
        Get recent emails with parsing
        Returns list of dicts with: {id, subject, body, date}
        """
        email_ids = self.search_emails(keywords, days)
        emails = []

        for email_id in email_ids:
            subject, body = self.get_email_body(email_id)
            if subject or body:
                emails.append({
                    "id": email_id,
                    "subject": subject,
                    "body": body,
                    "date": datetime.now().isoformat()
                })

        return emails
