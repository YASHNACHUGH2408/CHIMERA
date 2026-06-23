"""
Entity Extractor
================
Complaint text me se phone, UPI, email, URL, Telegram, Crypto dhundhta hai.
"""

import re   # re = Regular Expression (pattern matching tool)
import json # json = data ko structured format me dikhane ke liye


class EntityExtractor:
    """Text me se entities nikalne wali class."""

    def __init__(self):
        """Yahan apne patterns define karte hain."""
        
        # Phone number patterns
        self.phone_patterns = [
            r'\+91[\s\-]?[6-9]\d{9}',      # +91-9876543210
            r'0[6-9]\d{9}',                  # 09876543210
            r'(?<!\d)[6-9]\d{9}(?!\d)',      # 9876543210
            r'[6-9]\d{4}\s\d{5}',            # 98765 43210
        ]

        # UPI ID pattern: username@bankname
        self.upi_pattern = r'[a-zA-Z0-9.\-_]{2,49}@[a-zA-Z]{2,20}'

        # Email pattern
        self.email_pattern = r'[a-zA-Z0-9._%+\-]+@[a-zA-Z0-9.\-]+\.[a-zA-Z]{2,}'

        # URL pattern
        self.url_pattern = r'https?://[^\s<>"{}|\\^`\[\]]+'

        # Telegram links
        self.telegram_patterns = [
            r't\.me/[a-zA-Z0-9_]{5,32}',
            r'telegram\.me/[a-zA-Z0-9_]{5,32}',
            r'@([a-zA-Z0-9_]{5,32})',
        ]

        # Crypto wallets
        self.btc_pattern = r'\b[13][a-km-zA-HJ-NP-Z1-9]{25,34}\b'
        self.btc_bech32 = r'\bbc1[a-z0-9]{39,59}\b'
        self.eth_pattern = r'\b0x[a-fA-F0-9]{40}\b'

    def extract_phones(self, text):
        """Phone numbers nikalo."""
        results = []
        for pattern in self.phone_patterns:
            matches = re.findall(pattern, text)
            results.extend(matches)
        cleaned = []
        for p in results:
            p = re.sub(r'[\s\-]', '', p)
            if p not in cleaned:
                cleaned.append(p)
        return cleaned

    def extract_upi(self, text):
        """UPI IDs nikalo."""
        matches = re.findall(self.upi_pattern, text)
        known = ['paytm', 'ybl', 'upi', 'okicici', 'oksbi',
                 'okhdfcbank', 'phonepe', 'razorpay', 'apl']
        valid = []
        for m in matches:
            handle = m.split('@')[-1].lower()
            if any(k in handle for k in known) or len(handle) >= 2:
                valid.append(m)
        return list(set(valid))

    def extract_emails(self, text):
        """Emails nikalo."""
        return list(set(re.findall(self.email_pattern, text)))

    def extract_urls(self, text):
        """URLs nikalo."""
        return list(set(re.findall(self.url_pattern, text)))

    def extract_telegram(self, text):
        """Telegram links nikalo."""
        results = []
        for pattern in self.telegram_patterns:
            matches = re.findall(pattern, text)
            results.extend(matches)
        return list(set(results))

    def extract_crypto(self, text):
        """Crypto wallet addresses nikalo."""
        return {
            "bitcoin": list(set(re.findall(self.btc_pattern, text))),
            "bitcoin_bech32": list(set(re.findall(self.btc_bech32, text))),
            "ethereum": list(set(re.findall(self.eth_pattern, text))),
        }

    def extract_all(self, text):
        """SAB entities nikalo - main method."""
        if not text:
            return {
                "phone_numbers": [], "upi_ids": [],
                "email_addresses": [], "urls": [],
                "telegram_links": [],
                "crypto_wallets": {"bitcoin": [], "bitcoin_bech32": [], "ethereum": []},
                "total_entities": 0,
            }

        result = {
            "phone_numbers": self.extract_phones(text),
            "upi_ids": self.extract_upi(text),
            "email_addresses": self.extract_emails(text),
            "urls": self.extract_urls(text),
            "telegram_links": self.extract_telegram(text),
            "crypto_wallets": self.extract_crypto(text),
        }

        crypto_count = sum(len(v) for v in result["crypto_wallets"].values())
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
    sample = """
    I got a call from +91-9876543210. The person said he is from CBI.
    He asked me to pay Rs 50000 to fraud@paytm immediately.
    He told me to join t.me/scamgroup. Also email at scam@gmail.com
    and visit https://fake-site.com. Send BTC to 1A1zP1eP5QGefi2DMPTfTL5SLmv7DivfNa.
    """

    extractor = EntityExtractor()
    result = extractor.extract_all(sample)

    print("=" * 50)
    print("ENTITY EXTRACTION RESULTS")
    print("=" * 50)
    print(json.dumps(result, indent=2))