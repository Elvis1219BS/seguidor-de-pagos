from typing import Dict

class Categorizer:
    """Categorize payments based on type, concept, and amount"""

    # Mapping of keywords to categories
    CATEGORIES = {
        "Ingreso": ["yapeo", "transferencia recibida", "pago recibido"],
        "Supermercado": ["pvea", "plaza vea", "tambo", "mass ", "wong", "tottus", "metro", "oxxo", "supermercado"],
        "Alimentación": ["restaurant", "chifa", "sopas", "lupulosso", "cafe", "pizza", "comida", "delivery", "rappi", "pedidosya"],
        "Suscripciones": ["anthropic", "apple.com", "netflix", "spotify", "smart fit", "google", "youtube"],
        "Compras online": ["temu", "aliexpress", "amazon", "mercadolibre", "falabella"],
        "Transferencias": ["plin-"],
        "Seguros": ["interseguro", "rimac", "pacifico", "mapfre"],
        "Transporte": ["uber", "cabify", "didi", "taxi", "shalom", "transporte"],
        "Salud": ["farmacia", "inkafarma", "mifarma", "hospital", "clinica"],
        "Compra": ["vm*", "tienda"],
        "Servicios": ["servicio", "telefonía", "internet", "agua", "luz", "gas"],
        "Otros": []
    }

    @staticmethod
    def categorize(payment: Dict) -> Dict:
        """
        Add category to payment dict
        Returns payment dict with 'categoria' field
        """
        tipo = payment.get("tipo", "").lower()
        concepto = payment.get("concepto", "").lower()
        remitente = payment.get("remitente", "").lower()

        # Yape received = Income
        if tipo == "yape":
            payment["categoria"] = "Ingreso"
            return payment

        # Search for keywords in concepto and remitente
        search_text = f"{concepto} {remitente}".lower()

        for categoria, keywords in Categorizer.CATEGORIES.items():
            if categoria == "Ingreso":
                continue
            for keyword in keywords:
                if keyword in search_text:
                    payment["categoria"] = categoria
                    return payment

        payment["categoria"] = "Otros"
        return payment
