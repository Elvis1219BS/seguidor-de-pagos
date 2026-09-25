import re
from datetime import datetime
from typing import Optional, Dict

MONTHS = {
    "enero": 1, "febrero": 2, "marzo": 3, "abril": 4,
    "mayo": 5, "junio": 6, "julio": 7, "agosto": 8,
    "setiembre": 9, "septiembre": 9, "octubre": 10,
    "noviembre": 11, "diciembre": 12,
}

DATE_RE = re.compile(
    r'(\d{1,2})\s+de\s+(' + '|'.join(MONTHS) + r')\s+de\s+(\d{4})\s*-\s*(\d{1,2}):(\d{2})\s*([AP]\.?\s?M\.?)?',
    re.IGNORECASE,
)
YAPE_RE = re.compile(r'Recibiste un yapeo de\s+S/\s*([\d,]+\.?\d*)\s+de\s+(.+?)\.\s', re.IGNORECASE)
CARD_RE = re.compile(r'Realizaste un consumo de\s+S/\s*([\d,]+\.?\d*)\s+con tu Tarjeta de [^\n]*?\s+en\s+(.+?)\.\s', re.IGNORECASE)


class PaymentParser:
    """Parse payment notifications from BCP emails"""

    @staticmethod
    def parse_date(text: str) -> Optional[datetime]:
        m = DATE_RE.search(text)
        if not m:
            return None
        day, month, year, hour, minute, ampm = m.groups()
        hour = int(hour)
        if ampm:
            is_pm = ampm.upper().startswith("P")
            hour = hour % 12 + (12 if is_pm else 0)
        return datetime(int(year), MONTHS[month.lower()], int(day), hour, int(minute))

    @staticmethod
    def _amount(raw: str) -> float:
        return float(raw.replace(",", ""))

    @staticmethod
    def parse_yape(body: str) -> Optional[Dict]:
        m = YAPE_RE.search(body + " ")
        if not m:
            return None
        remitente = m.group(2).strip()
        fecha = PaymentParser.parse_date(body) or datetime.now()
        return {
            "fecha": fecha.isoformat(),
            "monto": PaymentParser._amount(m.group(1)),
            "tipo": "Yape",
            "concepto": f"Yapeo de {remitente}",
            "remitente": remitente,
        }

    @staticmethod
    def parse_tarjeta(body: str) -> Optional[Dict]:
        m = CARD_RE.search(body + " ")
        if not m:
            return None
        empresa = m.group(2).strip()
        fecha = PaymentParser.parse_date(body) or datetime.now()
        return {
            "fecha": fecha.isoformat(),
            "monto": PaymentParser._amount(m.group(1)),
            "tipo": "Tarjeta",
            "concepto": empresa,
            "remitente": empresa,
        }

    @staticmethod
    def parse_email(body: str, subject: str) -> Optional[Dict]:
        if not body:
            return None
        return PaymentParser.parse_yape(body) or PaymentParser.parse_tarjeta(body)
