"""
Entity Normalizer
=================
Extracted entities ko clean aur standard format me convert karta hai.
"""


class EntityNormalizer:
    """Entities ko clean aur standard format me lana."""

    def normalize_phone(self, phone):
        """Phone number ko standard format me convert karo."""
        cleaned = ""
        for char in phone:
            if char.isdigit() or char == '+':
                cleaned = cleaned + char

        if cleaned.startswith('+91'):
            return cleaned
        if cleaned.startswith('0') and len(cleaned) == 11:
            return '+91' + cleaned[1:]
        if len(cleaned) == 10 and cleaned[0] in '6789':
            return '+91' + cleaned
        if cleaned.startswith('+'):
            return cleaned
        return phone

    def normalize_upi(self, upi_id):
        """UPI ID ko lowercase karo."""
        return upi_id.strip().lower()

    def normalize_email(self, email):
        """Email ko lowercase karo."""
        return email.strip().lower()

    def normalize_url(self, url):
        """URL se trailing slash hatao."""
        url = url.strip()
        if url.endswith('/'):
            url = url[:-1]
        return url

    def normalize_telegram(self, tg_link):
        """Telegram link ko standard format me convert karo."""
        tg_link = tg_link.strip()
        if tg_link.startswith('@'):
            return "https://t.me/" + tg_link[1:]
        if tg_link.startswith('t.me/'):
            return "https://" + tg_link
        tg_link = tg_link.replace('telegram.me/', 't.me/')
        return tg_link

    def normalize_all(self, entities):
        """SAB entities ko normalize karo - main method."""

        phone_set = set()
        for phone in entities.get("phone_numbers", []):
            phone_set.add(self.normalize_phone(phone))

        upi_set = set()
        for upi in entities.get("upi_ids", []):
            upi_set.add(self.normalize_upi(upi))

        email_set = set()
        for email in entities.get("email_addresses", []):
            email_set.add(self.normalize_email(email))

        url_set = set()
        for url in entities.get("urls", []):
            url_set.add(self.normalize_url(url))

        tg_set = set()
        for tg in entities.get("telegram_links", []):
            tg_set.add(self.normalize_telegram(tg))

        crypto = {}
        for coin, addrs in entities.get("crypto_wallets", {}).items():
            crypto[coin] = list(set(a.strip() for a in addrs))

        result = {
            "phone_numbers": sorted(list(phone_set)),
            "upi_ids": sorted(list(upi_set)),
            "email_addresses": sorted(list(email_set)),
            "urls": sorted(list(url_set)),
            "telegram_links": sorted(list(tg_set)),
            "crypto_wallets": crypto,
        }

        crypto_count = sum(len(v) for v in crypto.values())
        result["total_entities"] = (
            len(result["phone_numbers"]) +
            len(result["upi_ids"]) +
            len(result["email_addresses"]) +
            len(result["urls"]) +
            len(result["telegram_links"]) +
            crypto_count
        )
        return result


# ---- TESTING ----
if __name__ == "__main__":
    from entity_extractor import EntityExtractor
    import json

    sample = "Call +91-9876543210 or 98765 43210. Pay to Fraud@PayTM. Email: Scam@Gmail.COM"

    extractor = EntityExtractor()
    normalizer = EntityNormalizer()

    raw = extractor.extract_all(sample)
    clean = normalizer.normalize_all(raw)

    print("BEFORE (raw):")
    print(json.dumps(raw, indent=2))
    print("\nAFTER (normalized):")
    print(json.dumps(clean, indent=2))