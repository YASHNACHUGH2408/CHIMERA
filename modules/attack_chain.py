"""
Attack Chain Reconstructor
===========================
Scam ka step-by-step flow reconstruct karta hai.
Contact → Trust → Fear → Demand → Payment → Isolation → Crypto
"""


class AttackChainReconstructor:
    """Attack chain step-by-step banata hai."""

    # Stages define karo
    STAGES = [
        {
            "name": "CONTACT",
            "desc": "Scammer ne contact kiya",
            "keywords": [
                "call from", "received call", "got a message",
                "whatsapp message", "sms from", "email from",
                "contacted by", "approached by", "got call",
                "message on", "received a call", "phone call",
            ]
        },
        {
            "name": "TRUST",
            "desc": "Trust build kiya / Authority impersonate kiya",
            "keywords": [
                "officer", "sir", "madam", "executive",
                "bank manager", "customer care", "official",
                "i am from", "this is", "speaking", "representative",
            ]
        },
        {
            "name": "FEAR",
            "desc": "Daraya / Threat kiya",
            "keywords": [
                "arrest", "jail", "blocked", "frozen", "suspended",
                "legal action", "crime", "warrant", "seize",
                "penalty", "danger", "account blocked",
                "will be arrested", "criminal case",
            ]
        },
        {
            "name": "DEMAND",
            "desc": "Paisa maanga",
            "keywords": [
                "pay", "transfer", "send money", "deposit",
                "amount of", "fine of", "fee of", "rs",
                "payment required", "pay immediately",
                "you need to pay", "have to pay",
            ]
        },
        {
            "name": "PAYMENT",
            "desc": "Payment channel diya",
            "keywords": [
                "upi", "account number", "ifsc", "bank transfer",
                "paytm", "google pay", "phonepe", "gpay",
                "wire transfer", "qr code", "neft", "imps",
            ]
        },
        {
            "name": "ISOLATION",
            "desc": "Victim ko isolate kiya",
            "keywords": [
                "don't tell", "do not tell", "confidential",
                "secret", "between us", "don't share",
                "do not share", "tell no one", "private",
            ]
        },
        {
            "name": "CRYPTO",
            "desc": "Crypto me convert kiya",
            "keywords": [
                "bitcoin", "btc", "ethereum", "eth", "crypto",
                "wallet", "binance", "wazirx", "tether", "usdt",
            ]
        },
    ]

    def reconstruct(self, text, entities, dna_result):
        """Attack chain banao - MAIN METHOD."""
        text_lower = text.lower()
        chain = []

        for stage in self.STAGES:
            detected = False
            evidence = []

            # Keywords check karo
            for kw in stage["keywords"]:
                if kw in text_lower:
                    detected = True
                    evidence.append(f"Keyword: '{kw}'")

            # Entity-based detection
            if stage["name"] == "PAYMENT":
                if entities.get("upi_ids"):
                    detected = True
                    evidence.append(f"UPI: {entities['upi_ids']}")
                if entities.get("crypto_wallets"):
                    c = sum(len(v) for v in entities["crypto_wallets"].values())
                    if c > 0:
                        detected = True
                        evidence.append("Crypto wallet found")

            elif stage["name"] == "CONTACT":
                if entities.get("phone_numbers"):
                    detected = True
                    evidence.append(f"Phone: {entities['phone_numbers']}")
                if entities.get("telegram_links"):
                    detected = True
                    evidence.append(f"Telegram: {entities['telegram_links']}")

            # DNA-based detection
            vector = dna_result.get("dna_vector", {})
            if stage["name"] == "FEAR" and vector.get("fear", 0) > 0.3:
                detected = True
                evidence.append(f"DNA Fear: {vector['fear']:.2f}")
            if stage["name"] == "TRUST" and vector.get("authority", 0) > 0.3:
                detected = True
                evidence.append(f"DNA Authority: {vector['authority']:.2f}")

            chain.append({
                "stage": stage["name"],
                "desc": stage["desc"],
                "detected": detected,
                "evidence": evidence,
            })

        return chain

    def format_chain(self, chain):
        """Chain ko readable string me convert karo."""
        lines = []
        lines.append("=" * 50)
        lines.append("⛓️ ATTACK CHAIN RECONSTRUCTION")
        lines.append("=" * 50)

        detected_count = 0
        for i, step in enumerate(chain):
            icon = "✅" if step["detected"] else "⬜"
            lines.append(f"\n{icon} Step {i+1}: {step['stage']}")
            lines.append(f"   {step['desc']}")
            if step["evidence"]:
                for ev in step["evidence"]:
                    lines.append(f"   → {ev}")
            if step["detected"]:
                detected_count += 1

        lines.append(f"\nDetected: {detected_count}/{len(chain)} stages")
        return "\n".join(lines)


# ---- TESTING ----
if __name__ == "__main__":
    from entity_extractor import EntityExtractor
    from entity_normalizer import EntityNormalizer
    from scam_dna import ScamDNAEngine

    sample = """
    I received a call from +919876543210. He said he is a CBI officer.
    My account is blocked and I will be arrested within 24 hours.
    Pay Rs 50000 to fraud@paytm immediately. Don't tell anyone.
    """

    ext = EntityExtractor()
    norm = EntityNormalizer()
    dna_eng = ScamDNAEngine()
    chain_eng = AttackChainReconstructor()

    raw = ext.extract_all(sample)
    entities = norm.normalize_all(raw)
    dna = dna_eng.analyze(sample)
    chain = chain_eng.reconstruct(sample, entities, dna)

    print(chain_eng.format_chain(chain))