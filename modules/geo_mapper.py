"""
Geo Mapper - FIXED with Connection Lines
"""

import os
from collections import defaultdict

WORLD_CITIES = {
    "delhi": (28.7041, 77.1025), "new delhi": (28.6139, 77.2090),
    "mumbai": (19.0760, 72.8777), "bombay": (19.0760, 72.8777),
    "bangalore": (12.9716, 77.5946), "bengaluru": (12.9716, 77.5946),
    "hyderabad": (17.3850, 78.4867), "kolkata": (22.5726, 88.3639),
    "calcutta": (22.5726, 88.3639), "chennai": (13.0827, 80.2707),
    "madras": (13.0827, 80.2707), "pune": (18.5204, 73.8567),
    "ahmedabad": (23.0225, 72.5714), "jaipur": (26.9124, 75.7873),
    "lucknow": (26.8467, 80.9462), "bangkok": (13.7563, 100.5018),
    "dubai": (25.2048, 55.2708), "london": (51.5074, -0.1278),
    "new york": (40.7128, -74.0060), "singapore": (1.3521, 103.8198),
}

RISK_COLORS = {
    "CRITICAL": "#FF0000", "HIGH": "#FF6600", 
    "MEDIUM": "#FFB300", "LOW": "#00C853",
}

class GeoMapper:

    def extract_locations(self, text):
        if not text: return []
        found, seen, text_lower = [], set(), text.lower()
        for city in sorted(WORLD_CITIES.keys(), key=len, reverse=True):
            if city in text_lower and city not in seen:
                seen.add(city)
                found.append({"name": city.title(), "coords": WORLD_CITIES[city]})
        return found

    def create_folium_map(self, complaints_data):
        try:
            import folium
            from folium.plugins import MarkerCluster, HeatMap
        except ImportError:
            return None, 0

        india_center = [22.5, 78.9]
        m = folium.Map(location=india_center, zoom_start=5, tiles='OpenStreetMap')
        cluster = MarkerCluster(name="Cases").add_to(m)
        heat_data, total_pins, all_locations = [], 0, []

        # ⭐ लाइन खींचने के लिए एक अलग लिस्ट बना ली
        connection_points = []

        for comp in complaints_data:
            cid = comp.get("id", "?")
            text = comp.get("text", "")
            risk = comp.get("risk", {})
            rl = risk.get("risk_level", "MEDIUM")
            rs = risk.get("risk_score", 0)
            color = RISK_COLORS.get(rl, "#999")
            locs = self.extract_locations(text)

            for loc in locs:
                total_pins += 1
                lat, lon = loc["coords"]
                heat_data.append([lat, lon, rs / 100])
                all_locations.append([lat, lon])
                
                # ⭐ लाइन वाले points में जोड़ रहे हैं
                connection_points.append([lat, lon])

                popup_text = f"{cid}\nRisk: {rl} ({rs}/100)\n{loc['name']}"
                icon_color = "red" if rl == "CRITICAL" else "orange" if rl == "HIGH" else "beige" if rl == "MEDIUM" else "green"

                folium.Marker(
                    location=[lat, lon], popup=popup_text,
                    tooltip=f"{cid} | {loc['name']}",
                    icon=folium.Icon(color=icon_color, icon="info-sign")
                ).add_to(cluster)

                folium.Circle(
                    location=[lat, lon], radius=max(8000, (rs / 100) * 30000),
                    color=color, fill=True, fill_color=color, fill_opacity=0.1, weight=1
                ).add_to(m)

        # Add heatmap
        if heat_data:
            HeatMap(heat_data, radius=25, blur=15, min_opacity=0.2).add_to(m)

        # ══════════════════════════════════════════════════
        # ⭐ NEW: COMPLAINTS को CONNECT करने वाली LINES
        # ══════════════════════════════════════════════════
        if len(connection_points) > 1:
            # 1. एक मुख्य लाल लाइन जो सब को जोड़ेगी
            folium.PolyLine(
                connection_points,
                color="red",
                weight=2.5,
                opacity=0.6,
                dash_array='5, 5', # डैश वाली लाइन (..... ऐसी)
                popup="Attack Chain Connection",
                tooltip="Complaint Connection Path"
            ).add_to(m)

            # 2. सिर्फ Unique शहरों को जोड़ने वाली मोटी ब्लू लाइन
            unique_points = []
            seen_coords = set()
            for pt in connection_points:
                pt_tuple = (pt[0], pt[1])
                if pt_tuple not in seen_coords:
                    seen_coords.add(pt_tuple)
                    unique_points.append(pt)

            if len(unique_points) > 1:
                folium.PolyLine(
                    unique_points,
                    color="dodgerblue",
                    weight=4,
                    opacity=0.8,
                    popup="Unique Locations Network",
                    tooltip="Direct City-to-City Link"
                ).add_to(m)
                
                # 3. हर यूनिक शहर को एक-दूसरे से जोड़ने वाली हल्की ग्रे लाइनें (नेटवर्क इफेक्ट)
                for i in range(len(unique_points)):
                    for j in range(i + 1, len(unique_points)):
                        folium.PolyLine(
                            [unique_points[i], unique_points[j]],
                            color="gray",
                            weight=1,
                            opacity=0.2
                        ).add_to(m)

        # Fit bounds
        if all_locations:
            m.fit_bounds(all_locations, padding=(50, 50))
        else:
            folium.Marker(location=india_center, popup="No cities found", icon=folium.Icon(color="blue")).add_to(m)

        folium.LayerControl(collapsed=True).add_to(m)
        return m, total_pins

    # FALLBACK: File save
    def generate_map(self, complaints_data, filename="threat_map.html"):
        m, total_pins = self.create_folium_map(complaints_data)
        if m is None: return self._fallback(filename), 0
        filepath = os.path.join("sample_data", filename)
        os.makedirs("sample_data", exist_ok=True)
        m.save(filepath)
        return filepath, total_pins

    def _fallback(self, filename):
        fp = os.path.join("sample_data", filename)
        os.makedirs("sample_data", exist_ok=True)
        with open(fp, 'w') as f: f.write("<h2>Install folium: pip install folium</h2>")
        return fp