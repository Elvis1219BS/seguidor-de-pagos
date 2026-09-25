from google.oauth2.service_account import Credentials
from google.auth.transport.requests import Request
from google.oauth2.credentials import Credentials as UserCredentials
from google_auth_oauthlib.flow import InstalledAppFlow
from google.auth import default
from googleapiclient.discovery import build
from typing import List, Dict, Optional
import logging
import os

logger = logging.getLogger(__name__)

class SheetsClient:
    """Google Sheets API client"""

    SCOPES = ["https://www.googleapis.com/auth/spreadsheets"]

    def __init__(self, sheet_id: str, sheet_name: str = "Pagos"):
        self.sheet_id = sheet_id
        self.sheet_name = sheet_name
        self.service = None
        self.credentials = None

    def authenticate(self) -> bool:
        """Authenticate with Google Sheets API"""
        try:
            # Try to use service account first
            if os.path.exists("service_account.json"):
                self.credentials = Credentials.from_service_account_file(
                    "service_account.json", scopes=self.SCOPES
                )
                logger.info("✅ Authenticated with service account")
            else:
                creds = None
                if os.path.exists("token.json"):
                    creds = UserCredentials.from_authorized_user_file("token.json", self.SCOPES)
                if creds and creds.expired and creds.refresh_token:
                    creds.refresh(Request())
                if not creds or not creds.valid:
                    flow = InstalledAppFlow.from_client_secrets_file(
                        "credentials.json", self.SCOPES
                    )
                    creds = flow.run_local_server(port=0, open_browser=False)
                with open("token.json", "w") as f:
                    f.write(creds.to_json())
                self.credentials = creds
                logger.info("✅ Authenticated with OAuth2")

            self.service = build("sheets", "v4", credentials=self.credentials)
            return True

        except Exception as e:
            logger.error(f"❌ Authentication failed: {e}")
            logger.info("📝 Create credentials.json from Google Cloud Console")
            return False

    def append_row(self, values: List) -> bool:
        """Append a row to the sheet"""
        if not self.service:
            logger.error("Not authenticated")
            return False

        try:
            range_name = f"{self.sheet_name}!A:F"
            body = {
                "values": [values]
            }

            result = self.service.spreadsheets().values().append(
                spreadsheetId=self.sheet_id,
                range=range_name,
                valueInputOption="RAW",
                body=body
            ).execute()

            logger.info(f"✅ Row appended: {values[:3]}...")
            return True

        except Exception as e:
            logger.error(f"❌ Failed to append row: {e}")
            return False

    def append_payment(self, payment: Dict) -> bool:
        """Append a payment record to the sheet"""
        row = [
            payment.get("fecha", ""),
            payment.get("monto", ""),
            payment.get("tipo", ""),
            payment.get("concepto", ""),
            payment.get("categoria", ""),
            payment.get("remitente", "")
        ]
        return self.append_row(row)

    def get_existing_payments(self) -> List[List]:
        """Get all existing payments for deduplication"""
        if not self.service:
            return []

        try:
            range_name = f"{self.sheet_name}!A:F"
            result = self.service.spreadsheets().values().get(
                spreadsheetId=self.sheet_id,
                range=range_name,
                valueRenderOption="UNFORMATTED_VALUE"
            ).execute()

            return result.get("values", [])

        except Exception as e:
            logger.error(f"❌ Failed to get existing payments: {e}")
            return []

    def create_headers_if_needed(self) -> bool:
        """Create header row if sheet is empty"""
        existing = self.get_existing_payments()

        if existing and len(existing) > 0:
            return True

        headers = ["Fecha", "Monto", "Tipo", "Concepto", "Categoría", "Remitente"]
        return self.append_row(headers)
