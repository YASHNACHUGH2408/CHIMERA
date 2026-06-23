"""
Scam DNA Fingerprint Engine
============================
Scam text me deception patterns dhundhta hai aur unique fingerprint banata hai.

5 Signals:
1. FEAR       - Darane wali baatein
2. AUTHORITY  - Officer/babu banke baat karna
3. URGENCY    - Jaldi karo ka dabaav
4. MONEY      - Paisa maangna
5. ISOLATION  - Kisi ko mat batana
"""

import hashlib  # Unique ID generate karne ke liye


class ScamDNAEngine:
    """Scam DNA Fingerprint banane wali class."""

    def __init__(self):
        """Har signal ke liye keyword dictionary banao."""
        
        # FEAR keywords - darane wale shabd
        self.fear_keywords = {
            'arrest': 0.9, 'arrested': 0.9, 'jail': 0.85,
            'prison': 0.85, 'police': 0.7, 'seized': 0.8,
            'blocked': 0.7, 'suspend': 0.75, 'suspended': 0.75,
            'frozen': 0.8, 'freeze': 0.8, 'legal action': 0.85,
            'warrant': 0.9, 'crime': 0.7, 'criminal': 0.75,
            'threat': 0.75, 'account blocked': 0.85,
            'account seized': 0.9, 'punishment': 0.7,
        }

        # AUTHORITY keywords - officer banne wale shabd
        self.authority_keywords = {
            'cbi': 0.9, 'cyber crime': 0.9, 'cyber cell': 0.85,
            'income tax': 0.8, 'rbi': 0.85, 'reserve bank': 0.85,
            'government': 0.6, 'officer': 0.6, 'department': 0.5,
            'court': 0.6, 'judge': 0.7, 'i am calling from': 0.7,
            'this is from': 0.6, 'enforcement directorate': 0.9,
        }

        # URGENCY keywords - jaldi karo wale shabd
        self.urgency_keywords = {
            'immediately': 0.85, 'urgent': 0.8, 'right now': 0.85,
            'last warning': 0.9, 'final notice': 0.85,
            'last chance': 0.85, 'act now': 0.85, 'hurry': 0.7,
            'within 24 hours': 0.9, 'within 48 hours': 0.85,
            'today itself': 0.8, 'right away': 0.8,
            'deadline': 0.7, 'pay now': 0.85, 'transfer now': 0.85,
        }

        # MONEY keywords - paisa maangne wale shabd
        self.money_keywords = {
            'pay': 0.7, 'payment': 0.6, 'transfer': 0.7,
            'fine': 0.75, 'penalty': 0.75, 'fee': 0.5,
            'refund': 0.5, 'amount': 0.4, 'rupees': 0.4,
            'rs': 0.35, 'bitcoin': 0.6, 'crypto': 0.55,
            'upi': 0.5, 'send money': 0.8, 'pay immediately': 0.85,
        }

        # ISOLATION keywords - akela karne wale shabd
        self.isolation_keywords = {
            "don't tell anyone": 0.9, 'do not tell anyone': 0.9,
            "don't tell": 0.85, 'confidential': 0.7,
            'secret': 0.65, 'keep it secret': 0.85,
            'between us': 0.75, "don't share": 0.8,
            'do not share': 0.8, "don't inform": 0.8,
            'tell no one': 0.85, 'private matter': 0.7,
        }

    def _score_signal(self, text, keywords):
        """Ek signal ka score calculate karo (0 se 1)."""
        text_lower = text.lower()
        total_weight = 0.0
        found = 0

        for keyword, weight in keywords.items():
            if keyword in text_lower:
                total_weight += weight
                found += 1

        if found == 0:
            return 0.0

        avg = total_weight / found
        density = min(found / 5.0, 1.0)
        score = (avg * 0.6) + (density * 0.4)

        return round(min(score, 1.0), 3)

    def generate_vector(self, text):
        """5 signals ke scores nikalo - DNA Vector."""
        return {
            "fear": self._score_signal(text, self.fear_keywords),
            "authority": self._score_signal(text, self.authority_keywords),
            "urgency": self._score_signal(text, self.urgency_keywords),
            "money_pressure": self._score_signal(text, self.money_keywords),
            "isolation": self._score_signal(text, self.isolation_keywords),
        }

    def generate_dna_id(self, vector):
        """Unique DNA ID banao."""
        abbr = {
            "fear": "FA",
            "authority": "AU",
            "urgency": "UR",
            "money_pressure": "MN",
            "isolation": "IS",
        }

        dominant = []
        for signal, score in vector.items():
            if score >= 0.5:
                dominant.append(abbr[signal])

        if dominant:
            traits = "-".join(dominant)
            max_signal = max(vector, key=vector.get)
            max_val = vector[max_signal]
            level = "High" if max_val >= 0.7 else "Med"
            desc_id = f"CX-{traits}-{level}"
        else:
            desc_id = "CX-WEAK-Signal"

        vector_str = str(sorted(vector.items()))
        hash_code = hashlib.md5(vector_str.encode()).hexdigest()[:4].upper()
        hash_id = f"CX-DNA-{hash_code}"

        return {
            "hash_id": hash_id,
            "descriptive_id": desc_id,
            "dominant_traits": dominant,
        }

    def infer_category(self, vector):
        """Scam ka type pata karo DNA vector se."""
        f = vector["fear"]
        a = vector["authority"]
        u = vector["urgency"]
        m = vector["money_pressure"]
        i = vector["isolation"]

        if a > 0.5 and f > 0.4:
            return "Impersonation Scam", 0.85
        elif f > 0.5 and u > 0.4 and i > 0.2:
            return "Extortion Scam", 0.80
        elif m > 0.5 and u > 0.3:
            return "Payment Fraud", 0.70
        elif u > 0.5 and f > 0.3:
            return "Tech Support Scam", 0.65
        elif i > 0.4 and m > 0.3:
            return "Social Engineering Scam", 0.60
        elif f > 0.3 or u > 0.3:
            return "Phishing Attempt", 0.50
        else:
            return "Generic Fraud", 0.35

    def analyze(self, text):
        """Complete Scam DNA analysis - MAIN METHOD."""
        vector = self.generate_vector(text)
        ids = self.generate_dna_id(vector)
        category, confidence = self.infer_category(vector)
        strength = sum(vector.values()) / len(vector)

        return {
            "dna_vector": vector,
            "dna_ids": ids,
            "scam_category": category,
            "category_confidence": confidence,
            "overall_deception_strength": round(strength, 3),
        }


# ---- TESTING ----
if __name__ == "__main__":
    sample = """
    This is CBI officer Sharma calling from Cyber Crime Cell.
    Your bank account has been blocked. You will be ARRESTED 
    within 24 hours if you do not pay the penalty of Rs 50000 
    immediately. Do not tell anyone about this. Confidential matter.
    Act right now!
    """

    engine = ScamDNAEngine()
    result = engine.analyze(sample)

    print("=" * 50)
    print("🧬 SCAM DNA ANALYSIS")
    print("=" * 50)

    for signal, score in result["dna_vector"].items():
        filled = int(score * 20)
        empty = 20 - filled
        bar = "█" * filled + "░" * empty
        print(f"  {signal:20s} [{bar}] {score:.3f}")

    print(f"\nHash ID:       {result['dna_ids']['hash_id']}")
    print(f"Descriptive:   {result['dna_ids']['descriptive_id']}")
    print(f"Category:      {result['scam_category']}")
    print(f"Confidence:    {result['category_confidence']:.2f}")
    print(f"Strength:      {result['overall_deception_strength']:.3f}")