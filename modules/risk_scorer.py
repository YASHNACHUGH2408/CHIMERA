"""
Risk Scorer
===========
Entity density + Deception intensity = Risk Score (0-100)
"""


class RiskScorer:
    """Overall scam risk score calculate karta hai."""

    def _entity_score(self, entities):
        """Kitne suspicious entities mile? (max 40 points)

        Points:
        - Phone: 5 points each
        - UPI ID: 15 points each (direct money link!)
        - Email: 5 points each
        - URL: 8 points each
        - Telegram: 12 points each
        - Crypto: 20 points each (hard to trace!)
        """
        score = 0
        score += len(entities.get("phone_numbers", [])) * 5
        score += len(entities.get("upi_ids", [])) * 15
        score += len(entities.get("email_addresses", [])) * 5
        score += len(entities.get("urls", [])) * 8
        score += len(entities.get("telegram_links", [])) * 12

        crypto = entities.get("crypto_wallets", {})
        crypto_count = sum(len(v) for v in crypto.values())
        score += crypto_count * 20

        return min(score, 40.0)  # Max 40

    def _deception_score(self, dna_result):
        """DNA signals kitne strong hain? (max 60 points)

        Deception ko zyada weight diya hai (60/100)
        Kyunki manipulation sabse dangerous cheez hai.
        """
        strength = dna_result.get("overall_deception_strength", 0)
        score = strength * 60

        # Isolation bonus (bahut dangerous sign)
        vector = dna_result.get("dna_vector", {})
        if vector.get("isolation", 0) > 0.5:
            score += 5

        return min(score, 60.0)  # Max 60

    def calculate_risk(self, entities, dna_result):
        """Total risk score nikalo - MAIN METHOD.

        Total = Entity Score (max 40) + Deception Score (max 60) = max 100
        """
        ent = self._entity_score(entities)
        dec = self._deception_score(dna_result)
        total = round(ent + dec, 1)

        # Level decide karo
        if total >= 75:
            level = "CRITICAL"
            emoji = "🔴"
        elif total >= 50:
            level = "HIGH"
            emoji = "🟠"
        elif total >= 25:
            level = "MEDIUM"
            emoji = "🟡"
        else:
            level = "LOW"
            emoji = "🟢"

        # Risk factors list
        factors = []
        if entities.get("upi_ids"):
            factors.append(f"UPI IDs found: {len(entities['upi_ids'])}")
        if entities.get("crypto_wallets"):
            c = sum(len(v) for v in entities["crypto_wallets"].values())
            if c > 0:
                factors.append(f"Crypto wallets: {c}")
        if entities.get("telegram_links"):
            factors.append(f"Telegram links: {len(entities['telegram_links'])}")
            
        vector = dna_result.get("dna_vector", {})
        if vector.get("fear", 0) > 0.5:
            factors.append("Strong fear language")
        if vector.get("authority", 0) > 0.5:
            factors.append("Authority impersonation")
        if vector.get("urgency", 0) > 0.5:
            factors.append("Urgency tactics")
        if vector.get("isolation", 0) > 0.3:
            factors.append("Victim isolation")

        return {
            "risk_score": total,
            "risk_level": level,
            "risk_emoji": emoji,
            "entity_score": round(ent, 1),
            "deception_score": round(dec, 1),
            "factors": factors,
        }


# ---- TESTING ----
if __name__ == "__main__":
    from entity_extractor import EntityExtractor
    from entity_normalizer import EntityNormalizer
    from scam_dna import ScamDNAEngine
    import json

    sample = """
    CBI officer calling from Cyber Crime Cell. Account blocked.
    Arrest within 24 hours. Pay Rs 50000 to fraud@paytm immediately.
    Do not tell anyone. Confidential. Join t.me/secretchannel.
    BTC wallet: 1A1zP1eP5QGefi2DMPTfTL5SLmv7DivfNa.
    """

    ext = EntityExtractor()
    norm = EntityNormalizer()
    dna_eng = ScamDNAEngine()
    risk_eng = RiskScorer()

    raw = ext.extract_all(sample)
    entities = norm.normalize_all(raw)
    dna = dna_eng.analyze(sample)
    risk = risk_eng.calculate_risk(entities, dna)

    print("=" * 50)
    print("⚠️ RISK SCORE RESULTS")
    print("=" * 50)
    print(f"Risk Score:  {risk['risk_emoji']} {risk['risk_score']}/100")
    print(f"Risk Level:  {risk['risk_level']}")
    print(f"Entity Part: {risk['entity_score']}/40")
    print(f"Deception:   {risk['deception_score']}/60")
    print(f"\nRisk Factors:")
    for f in risk["factors"]:
        print(f"  ⚠ {f}")