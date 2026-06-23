"""
Cross-Complaint Linker
======================
Multiple complaints me shared entities dhundhta hai.
Agar same phone/UPI do complaints me hai = CONNECTED!
"""


class CrossComplaintLinker:
    """Complaints ke beech connections dhundhta hai."""

    def __init__(self):
        # entity → kaun kaun si complaints me aaya
        self.entity_map = {}
        # complaint_id → usme kaun kaun si entities hain
        self.comp_entities = {}

    def _get_all_entities(self, entities):
        """Sab entities ko flat list me convert karo."""
        result = set()

        for p in entities.get("phone_numbers", []):
            result.add(f"phone:{p}")
        for u in entities.get("upi_ids", []):
            result.add(f"upi:{u}")
        for e in entities.get("email_addresses", []):
            result.add(f"email:{e}")
        for u in entities.get("urls", []):
            result.add(f"url:{u}")
        for t in entities.get("telegram_links", []):
            result.add(f"telegram:{t}")
        for b in entities.get("crypto_wallets", {}).get("bitcoin", []):
            result.add(f"btc:{b}")
        for e in entities.get("crypto_wallets", {}).get("ethereum", []):
            result.add(f"eth:{e}")

        return result

    def add_complaint(self, comp_id, entities):
        """Ek complaint add karo."""
        all_ents = self._get_all_entities(entities)
        self.comp_entities[comp_id] = all_ents

        for ent in all_ents:
            if ent not in self.entity_map:
                self.entity_map[ent] = set()
            self.entity_map[ent].add(comp_id)

    def find_clusters(self):
        """Connected complaints ke groups dhundo (BFS algorithm)."""
        # Pehle adjacency banao
        adj = {}
        for ent, comp_ids in self.entity_map.items():
            ids = list(comp_ids)
            for i in range(len(ids)):
                for j in range(i + 1, len(ids)):
                    if ids[i] not in adj:
                        adj[ids[i]] = set()
                    if ids[j] not in adj:
                        adj[ids[j]] = set()
                    adj[ids[i]].add(ids[j])
                    adj[ids[j]].add(ids[i])

        # BFS se connected components dhundo
        visited = set()
        clusters = {}
        cluster_num = 0

        for cid in self.comp_entities:
            if cid not in visited:
                cluster_num += 1
                cluster_name = f"CL-{cluster_num:03d}"

                # BFS
                queue = [cid]
                visited.add(cid)
                members = set()

                while queue:
                    current = queue.pop(0)
                    members.add(current)
                    for neighbor in adj.get(current, set()):
                        if neighbor not in visited:
                            visited.add(neighbor)
                            queue.append(neighbor)

                clusters[cluster_name] = members

        return clusters

    def get_report(self):
        """Complete linking report banao."""
        clusters = self.find_clusters()

        report = {
            "total_complaints": len(self.comp_entities),
            "total_clusters": len(clusters),
            "clusters": [],
            "shared_entities": [],
        }

        for cname, members in clusters.items():
            cluster_info = {
                "cluster_id": cname,
                "count": len(members),
                "complaint_ids": sorted(list(members)),
            }

            # Shared entities within cluster
            member_list = sorted(list(members))
            if len(member_list) > 1:
                shared = self.comp_entities.get(member_list[0], set())
                for mid in member_list[1:]:
                    shared = shared.intersection(
                        self.comp_entities.get(mid, set())
                    )
                cluster_info["shared_entities"] = sorted(list(shared))
            else:
                cluster_info["shared_entities"] = []

            report["clusters"].append(cluster_info)

        # All shared entities across complaints
        for ent, comp_ids in self.entity_map.items():
            if len(comp_ids) > 1:
                report["shared_entities"].append({
                    "entity": ent,
                    "in_complaints": sorted(list(comp_ids)),
                })

        return report


# ---- TESTING ----
if __name__ == "__main__":
    import json
    from entity_extractor import EntityExtractor
    from entity_normalizer import EntityNormalizer

    samples = [
        {"id": "FIR-001", "text": "Call from +919876543210. Pay scam@paytm. t.me/fraudgrp"},
        {"id": "FIR-002", "text": "Same 9876543210 called. Pay different@ybl"},
        {"id": "FIR-003", "text": "t.me/fraudgrp crypto. BTC: 1BvBMSEYstWetqTFn5Au4m4GFg7xJaNVN2"},
        {"id": "FIR-004", "text": "Buy vitamins from health@gmail.com"},
    ]

    ext = EntityExtractor()
    norm = EntityNormalizer()
    linker = CrossComplaintLinker()

    for s in samples:
        raw = ext.extract_all(s["text"])
        entities = norm.normalize_all(raw)
        linker.add_complaint(s["id"], entities)

    report = linker.get_report()
    
    print("=" * 50)
    print("🔗 CROSS-COMPLAINT LINKING REPORT")
    print("=" * 50)
    print(json.dumps(report, indent=2, default=str))