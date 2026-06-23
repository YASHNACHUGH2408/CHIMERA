"""
Crime Graph Engine
==================
Entities ke beech ka connection ek graph me dikhata hai.
Node = Entity (phone, UPI, etc.)
Edge = Connection (same complaint me appear hua)
"""

import networkx as nx
from pyvis.network import Network
import os


class CrimeGraphEngine:
    """Crime correlation graph banata aur dikhata hai."""

    # Har entity type ka rang
    COLORS = {
        "phone": "#FF6B6B",
        "upi": "#4ECDC4",
        "email": "#45B7D1",
        "url": "#96CEB4",
        "telegram": "#FFEAA7",
        "bitcoin": "#F39C12",
        "ethereum": "#9B59B6",
        "complaint": "#FF0000",
    }

    SIZES = {
        "phone": 25, "upi": 30, "email": 20,
        "url": 22, "telegram": 28,
        "bitcoin": 35, "ethereum": 35,
        "complaint": 45,
    }

    def build_graph(self, complaints_data):
        """Graph banao multiple complaints se.

        complaints_data = list of:
            {"complaint_id": "FIR-001", "entities": {...}}
        """
        G = nx.Graph()

        for comp in complaints_data:
            cid = comp["complaint_id"]
            entities = comp["entities"]

            # Complaint node (center hub)
            comp_node = f"COMPLAINT:{cid}"
            G.add_node(comp_node,
                       label=f"📋 {cid}",
                       entity_type="complaint",
                       color=self.COLORS["complaint"],
                       size=self.SIZES["complaint"])

            # Sab entity nodes banao
            all_nodes = []

            for phone in entities.get("phone_numbers", []):
                nid = f"phone:{phone}"
                G.add_node(nid, label=f"📞 {phone}",
                           entity_type="phone",
                           color=self.COLORS["phone"],
                           size=self.SIZES["phone"])
                all_nodes.append(nid)

            for upi in entities.get("upi_ids", []):
                nid = f"upi:{upi}"
                G.add_node(nid, label=f"💳 {upi}",
                           entity_type="upi",
                           color=self.COLORS["upi"],
                           size=self.SIZES["upi"])
                all_nodes.append(nid)

            for email in entities.get("email_addresses", []):
                nid = f"email:{email}"
                G.add_node(nid, label=f"📧 {email}",
                           entity_type="email",
                           color=self.COLORS["email"],
                           size=self.SIZES["email"])
                all_nodes.append(nid)

            for url in entities.get("urls", []):
                nid = f"url:{url[:30]}"
                G.add_node(nid, label=f"🔗 {url[:25]}",
                           entity_type="url",
                           color=self.COLORS["url"],
                           size=self.SIZES["url"])
                all_nodes.append(nid)

            for tg in entities.get("telegram_links", []):
                nid = f"tg:{tg}"
                G.add_node(nid, label=f"✈️ {tg}",
                           entity_type="telegram",
                           color=self.COLORS["telegram"],
                           size=self.SIZES["telegram"])
                all_nodes.append(nid)

            for btc in entities.get("crypto_wallets", {}).get("bitcoin", []):
                nid = f"btc:{btc[:10]}"
                G.add_node(nid, label=f"₿ {btc[:10]}...",
                           entity_type="bitcoin",
                           color=self.COLORS["bitcoin"],
                           size=self.SIZES["bitcoin"])
                all_nodes.append(nid)

            for eth in entities.get("crypto_wallets", {}).get("ethereum", []):
                nid = f"eth:{eth[:10]}"
                G.add_node(nid, label=f"Ξ {eth[:10]}...",
                           entity_type="ethereum",
                           color=self.COLORS["ethereum"],
                           size=self.SIZES["ethereum"])
                all_nodes.append(nid)

            # Complaint node ko sab entities se connect karo
            for enode in all_nodes:
                G.add_edge(comp_node, enode, color="#555555")

            # Same complaint ke entities ko aapas me connect karo
            for i in range(len(all_nodes)):
                for j in range(i + 1, len(all_nodes)):
                    G.add_edge(all_nodes[i], all_nodes[j],
                               color="#FF6347", width=2)

        return G

    def visualize(self, G, filename="crime_graph.html"):
        """Interactive HTML graph banao."""
        if len(G.nodes) == 0:
            print("Graph empty hai!")
            return None

        net = Network(height="650px", width="100%",
                      bgcolor="#1a1a2e", font_color="white")

        net.barnes_hut(gravity=-8000, central_gravity=0.3,
                       spring_length=150, spring_strength=0.001,
                       damping=0.09)

        for node, data in G.nodes(data=True):
            net.add_node(node,
                         label=data.get("label", node),
                         color=data.get("color", "#FFF"),
                         size=data.get("size", 20),
                         title=f"Type: {data.get('entity_type', '?')}")

        for src, tgt, data in G.edges(data=True):
            net.add_edge(src, tgt,
                         color=data.get("color", "#555"),
                         width=data.get("width", 1))

        filepath = os.path.join("sample_data", filename)
        os.makedirs("sample_data", exist_ok=True)
        net.save_graph(filepath)
        print(f"✅ Graph saved: {filepath}")
        return filepath

    def get_stats(self, G):
        """Graph ke stats return karo."""
        type_counts = {}
        for node, data in G.nodes(data=True):
            t = data.get("entity_type", "unknown")
            type_counts[t] = type_counts.get(t, 0) + 1

        return {
            "nodes": G.number_of_nodes(),
            "edges": G.number_of_edges(),
            "type_counts": type_counts,
        }


# ---- TESTING ----
if __name__ == "__main__":
    from entity_extractor import EntityExtractor
    from entity_normalizer import EntityNormalizer

    complaints = [
        {"complaint_id": "FIR-001",
         "text": "Call from +919876543210. Pay to scam@paytm. Join t.me/fraudgrp."},
        {"complaint_id": "FIR-002",
         "text": "Same number 9876543210. Pay to different@ybl. Email: fraud@gmail.com"},
        {"complaint_id": "FIR-003",
         "text": "t.me/fraudgrp me crypto investment. BTC: 1BvBMSEYstWetqTFn5Au4m4GFg7xJaNVN2"},
    ]

    ext = EntityExtractor()
    norm = EntityNormalizer()
    gengine = CrimeGraphEngine()

    processed = []
    for c in complaints:
        raw = ext.extract_all(c["text"])
        entities = norm.normalize_all(raw)
        processed.append({"complaint_id": c["complaint_id"], "entities": entities})

    G = gengine.build_graph(processed)
    gengine.visualize(G, "test_graph.html")
    print(gengine.get_stats(G))