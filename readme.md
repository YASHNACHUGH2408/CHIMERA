# 🧬 CHIMERA-X Pro
### AI-Powered Cyber Deception Intelligence System
### साइबर धोखाधड़ी खुफिया प्रणाली

<p align="center">
  <img src="https://img.shields.io/badge/Python-3.9%2B-blue?style=for-the-badge&logo=python&logoColor=white"/>
  <img src="https://img.shields.io/badge/Streamlit-1.32%2B-FF4B4B?style=for-the-badge&logo=streamlit&logoColor=white"/>
  <img src="https://img.shields.io/badge/Claude%20AI-Anthropic-8B5CF6?style=for-the-badge"/>
  <img src="https://img.shields.io/badge/License-MIT-green?style=for-the-badge"/>
  <img src="https://img.shields.io/badge/Status-Active-brightgreen?style=for-the-badge"/>
</p>

<p align="center">
  <b>Built for Indian Cyber Crime Investigators, Police Cyber Cells, and Bank Fraud Teams</b><br/>
  <i>Analyze scam complaints, detect patterns, map threat locations globally, and generate AI-powered forensic reports — all in one dashboard.</i>
</p>

---

## 📸 Screenshots

> Dashboard with Glassmorphism UI · Global Threat Map with Cross-Case Links · Scam DNA Lab · AI Investigation Reports

---

## 🚀 What is CHIMERA-X?

**CHIMERA-X Pro** is an open-source cyber crime intelligence platform designed specifically for analyzing Indian cyber fraud complaints. It uses AI to extract suspects, map threat locations across the world, detect scam patterns, and generate court-ready investigation reports.

Whether you are a **cyber crime officer**, **bank fraud analyst**, or **security researcher** — CHIMERA-X turns raw complaint text into actionable intelligence within seconds.

---

## ✨ Key Features

| Feature | Description |
|---|---|
| 🧬 **Scam DNA Engine** | Fingerprints every complaint with a unique deception signature — detects fear, urgency, authority, money pressure & isolation tactics |
| 🤖 **Claude AI Investigator** | Generates full forensic reports using Anthropic Claude — suspect profiling, IOCs, investigation steps, victim counseling |
| 🗺️ **Global Threat Map** | Plots scam locations on a world map with **cross-case link lines** showing how cases are connected via shared UPIs, phones, emails |
| 🔥 **Heatmap Layer** | Visual hotspot detection — see which cities have the highest threat concentration |
| 🕸️ **Crime Graph** | Interactive network graph showing connections between suspects, phone numbers, UPI IDs across all complaints |
| 🔗 **Cross-Complaint Linker** | Automatically detects when the same phone number, UPI ID or email appears in multiple complaints — connects the dots |
| ⛓️ **Attack Chain Reconstruction** | Rebuilds the scammer's step-by-step playbook from complaint text |
| 💬 **AI Chat Assistant** | Ask CHIMERA-AI anything in Hindi, English or Hinglish — get instant expert answers |
| 📊 **Risk Scoring** | 0–100 risk score per complaint with CRITICAL / HIGH / MEDIUM / LOW classification |
| 📤 **Export** | Download full JSON report or CSV summary for court filings and case records |

---

## 🧠 How It Works

```
Complaint Text (Hindi/English)
         │
         ▼
┌─────────────────────┐
│   Entity Extractor  │  → Phone numbers, UPI IDs, emails, URLs, crypto wallets, Telegram links
└─────────────────────┘
         │
         ▼
┌─────────────────────┐
│   Scam DNA Engine   │  → Deception vector: fear / authority / urgency / money / isolation
└─────────────────────┘
         │
         ▼
┌─────────────────────┐
│    Risk Scorer      │  → Score 0-100, Level: CRITICAL / HIGH / MEDIUM / LOW
└─────────────────────┘
         │
         ▼
┌─────────────────────┐
│  Attack Chain       │  → Reconstructs scammer's step-by-step attack method
└─────────────────────┘
         │
         ▼
┌─────────────────────┐
│  Claude AI Report   │  → Full forensic report: profiling, IOCs, recommendations
└─────────────────────┘
         │
         ▼
┌─────────────────────┐
│  Geo Mapper + Graph │  → World map with linked cases + crime graph visualization
└─────────────────────┘
```

---

## 🛠️ Tech Stack

| Layer | Technology |
|---|---|
| **Frontend / UI** | Streamlit (Glassmorphism dark theme) |
| **AI Engine** | Anthropic Claude (claude-sonnet-4) |
| **NLP / NER** | spaCy (en_core_web_sm) |
| **Maps** | Folium + OpenStreetMap + Google Maps tiles |
| **Graph Engine** | NetworkX + PyVis |
| **Entity Extraction** | Custom Regex + spaCy NER |
| **Geocoding** | Built-in 500+ city dictionary + Nominatim API fallback |
| **Language** | Python 3.9+ |

---

## ⚙️ Installation & Setup

### Step 1 — Clone the repo

```bash
git clone https://github.com/YASHNACHUGH2408/CHIMERA-X-Pro.git
cd CHIMERA-X-Pro
```

### Step 2 — Install dependencies

```bash
pip install streamlit folium spacy anthropic networkx pyvis
```

### Step 3 — Download spaCy language model

```bash
python -m spacy download en_core_web_sm
```

### Step 4 — Run the app

```bash
streamlit run app.py
```

Browser mein automatically `http://localhost:8501` pe khul jayega ✅

---

## 🔑 API Key Setup (for AI features)

CHIMERA-X uses **Anthropic Claude API** for AI investigation reports and chat assistant.

1. Go to [console.anthropic.com](https://console.anthropic.com) and create a free account
2. Generate your API key
3. In the app → Sidebar → ⚙️ Settings → paste your key

> **Note:** All other features (entity extraction, DNA analysis, maps, graphs) work **without** an API key. AI features are optional.

---

## 📁 Project Structure

```
CHIMERA-X-Pro/
│
├── app.py                          # Main Streamlit application
│
├── modules/
│   ├── entity_extractor.py         # Extracts phones, UPIs, emails, URLs, crypto
│   ├── entity_normalizer.py        # Cleans and normalizes extracted entities
│   ├── scam_dna.py                 # Scam DNA fingerprinting engine
│   ├── risk_scorer.py              # Risk score calculator (0-100)
│   ├── graph_engine.py             # Crime graph builder (NetworkX + PyVis)
│   ├── cross_linker.py             # Cross-complaint entity linker
│   ├── attack_chain.py             # Attack chain reconstructor
│   └── geo_mapper.py               # Global threat map with link lines
│
├── sample_data/
│   └── sample_complaints.json      # Sample cyber crime complaints for demo
│
└── requirements.txt                # Python dependencies
```

---

## 📋 Supported Scam Types

CHIMERA-X can detect and analyze the following categories of cyber fraud:

- 🚔 **Digital Arrest Scam** — Fake CBI/ED/Police calls threatening arrest
- 💰 **Investment / Trading Scam** — Fake crypto / stock platforms with guaranteed returns
- 👔 **Job Scam** — Fake work-from-home offers with registration fees
- 🏦 **KYC / Bank Fraud** — Fake bank messages asking for OTP, card details
- 🎰 **Lottery Scam** — Fake prize winning messages with advance fee demands
- 💘 **Romance Scam** — Fake relationships leading to financial fraud
- 🛒 **OLX / Marketplace Fraud** — Fake buyers/sellers on e-commerce platforms
- 🎯 **Phishing** — Fake websites/links stealing login credentials
- 📱 **SIM Swap Fraud** — Unauthorized SIM replacement to hijack accounts
- 🪙 **Crypto Scam** — Fake wallets, rug pulls, fake exchanges

---

## 🗺️ Threat Map Features

The global threat map includes:

- **500+ Indian and international cities** pre-loaded
- **Marker clustering** — multiple complaints in one area auto-group
- **Cross-case link lines** — dashed colored lines connect locations where the same suspect (UPI/phone/email) appears in multiple complaints
- **Heatmap layer** — red hotspots show high threat concentration areas
- **4 map styles** — Google Maps, Satellite, Dark Mode, Light Mode
- **Click markers** for full complaint details
- **Click link lines** to see which entity connects those cases

---

## 💡 Usage Guide

### Load Sample Data
Click **📂 Load** in the sidebar to load 10 pre-loaded sample complaints and explore all features immediately.

### Submit New Complaint
1. Go to **📝 New Complaint**
2. Enter Complaint ID (e.g. FIR-001)
3. Paste complaint text (Hindi or English)
4. Click **🔍 Analyze** for instant results
5. Click **🤖 Analyze + AI Report** for full Claude AI forensic report

### View Threat Map
Go to **🗺️ Threat Map** — all complaints with city names are automatically plotted. Cases linked by shared suspects show colored dashed lines between them.

### Cross-Case Intelligence
Go to **🔗 Cross Links** — see which phone numbers, UPI IDs or emails appear across multiple complaints. These are your primary suspects.

---

## 🎯 Who Is This For?

| User | How they use CHIMERA-X |
|---|---|
| 👮 **Cyber Crime Police** | Analyze FIRs, find suspect links across cases, generate investigation reports |
| 🏦 **Bank Fraud Teams** | Detect UPI/account patterns, integrate via API, bulk upload transactions |
| 🛡️ **NGOs / Helplines** | Classify complaint type, assess severity, generate victim counseling scripts |
| 🔬 **Security Researchers** | Study scam patterns, DNA signatures, attack chains at scale |
| 🎓 **Students / Learners** | Learn about Indian cyber fraud patterns and forensic analysis |

---

## 🤝 Contributing

Contributions are welcome! Here's how:

1. Fork the repository
2. Create your branch: `git checkout -b feature/your-feature`
3. Commit changes: `git commit -m 'Add your feature'`
4. Push: `git push origin feature/your-feature`
5. Open a Pull Request

### Ideas for contribution
- Add more Indian cities to the geo-mapper
- Add new scam category detection rules in `scam_dna.py`
- Improve entity extraction for Hindi text
- Add new visualization types
- Translate UI to more Indian languages

---

## 📄 License

This project is licensed under the **MIT License** — free to use, modify and distribute.

---

## ⚠️ Disclaimer

CHIMERA-X Pro is a **research and investigation assistance tool**. It is designed to help law enforcement and security professionals analyze cyber crime complaints. It does not constitute legal advice. All AI-generated reports should be reviewed by qualified investigators before use in legal proceedings.

---

## 🙏 Acknowledgements

- [Anthropic](https://anthropic.com) — Claude AI API
- [Streamlit](https://streamlit.io) — Web app framework
- [Folium](https://python-visualization.github.io/folium/) — Interactive maps
- [spaCy](https://spacy.io) — NLP and NER
- [NetworkX](https://networkx.org) + [PyVis](https://pyvis.readthedocs.io) — Graph visualization
- [OpenStreetMap Nominatim](https://nominatim.org) — Free geocoding API

---

<p align="center">
  Made with ❤️ for India's cyber crime fighters<br/>
  <b>भारत के साइबर अपराध सेनानियों के लिए</b>
</p>