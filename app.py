"""
CHIMERA-X Lite - Final Bilingual Dashboard (AI + Map)
======================================================
Run: streamlit run app.py
"""

import streamlit as st
import json
import os
import sys
import time
sys.path.insert(0, os.path.join(os.path.dirname(__file__), 'modules'))

from entity_extractor import EntityExtractor
from entity_normalizer import EntityNormalizer
from scam_dna import ScamDNAEngine
from risk_scorer import RiskScorer
from graph_engine import CrimeGraphEngine
from cross_linker import CrossComplaintLinker
from attack_chain import AttackChainReconstructor
from geo_mapper import GeoMapper

# ⭐ MAP KIT CHECK - Top pe check karlo
try:
    from streamlit_folium import st_folium
    HAS_ST_FOLIUM = True
except ImportError:
    HAS_ST_FOLIUM = False

# ============================================================
# PAGE SETUP
# ============================================================
st.set_page_config(
    page_title="CHIMERA-X Lite | साइबर धोखाधड़ी प्रणाली",
    page_icon="🧬",
    layout="wide"
)

# ============================================================
# ENGINES INIT
# ============================================================
@st.cache_resource
def load_engines():
    return {
        "ext": EntityExtractor(),
        "norm": EntityNormalizer(),
        "dna": ScamDNAEngine(),
        "risk": RiskScorer(),
        "graph": CrimeGraphEngine(),
        "linker": CrossComplaintLinker(),
        "chain": AttackChainReconstructor(),
        "geo": GeoMapper(),
    }

eng = load_engines()

# ============================================================
# SESSION STATE
# ============================================================
if "results" not in st.session_state:
    st.session_state.results = []

# ============================================================
# HELPER: Full analysis pipeline
# ============================================================
def full_analysis(text, comp_id):
    raw = eng["ext"].extract_all(text)
    entities = eng["norm"].normalize_all(raw)
    dna = eng["dna"].analyze(text)
    risk = eng["risk"].calculate_risk(entities, dna)
    chain = eng["chain"].reconstruct(text, entities, dna)
    return {
        "id": comp_id, "text": text, "entities": entities,
        "dna": dna, "risk": risk, "chain": chain,
    }

# ============================================================
# HEADER
# ============================================================
st.markdown("<h1 style='text-align:center;color:#FF4B4B;'>🧬 CHIMERA-X Lite</h1>", unsafe_allow_html=True)
st.markdown("<p style='text-align:center;color:#888;'>AI-Powered Cyber Deception Intelligence System <br> (AI-संचालित साइबर धोखाधड़ी खुफिया प्रणाली)</p>", unsafe_allow_html=True)

# ============================================================
# SIDEBAR
# ============================================================
with st.sidebar:
    st.markdown("# 🧬")
    st.title("📌 Navigation / मार्गदर्शन")
    page = st.radio("Page / पृष्ठ:", [
        "🏠 Dashboard / डैशबोर्ड",
        "📝 New Complaint / नई शिकायत",
        "🧬 Scam DNA Lab / स्कैम डीएनए लैब",
        "🕸️ Crime Graph / अपराध ग्राफ",
        "🗺️ Threat Map / थ्रेट मैप",
        "🔗 Cross Links / क्रॉस लिंक",
        "⛓️ Attack Chain / हमले की श्रृंखला",
        "🤖 AI Investigator / एआई जांचकर्ता",
        "📤 Export / रिपोर्ट डाउनलोड",
    ], label_visibility="collapsed")

    st.markdown("---")
    st.metric("Analyzed Complaints / विश्लेषित शिकायतें", len(st.session_state.results))

    if st.button("📂 Load Sample Data / नमूना डेटा लोड करें", use_container_width=True):
        path = os.path.join("sample_data", "sample_complaints.json")
        if os.path.exists(path):
            with open(path, 'r', encoding='utf-8') as f:
                samples = json.load(f)
            st.session_state.results = []
            for s in samples:
                r = full_analysis(s["complaint_text"], s["complaint_id"])
                st.session_state.results.append(r)
            st.success(f"Loaded {len(samples)} complaints! / शिकायतें लोड हो गईं!")
            st.rerun()
        else:
            st.error("sample_data/sample_complaints.json not found!")

    if st.button("🗑️ Clear All / सब मिटाएं", use_container_width=True):
        st.session_state.results = []
        st.rerun()

# ============================================================
# PAGE: DASHBOARD
# ============================================================
if page == "🏠 Dashboard / डैशबोर्ड":
    st.header("🏠 Investigation Dashboard / जांच डैशबोर्ड")

    if not st.session_state.results:
        st.info("No complaints yet. / अभी तक कोई शिकायत नहीं।")
    else:
        c1, c2, c3, c4 = st.columns(4)
        total = len(st.session_state.results)
        critical = sum(1 for r in st.session_state.results if r["risk"]["risk_level"] == "CRITICAL")
        high = sum(1 for r in st.session_state.results if r["risk"]["risk_level"] == "HIGH")
        avg = sum(r["risk"]["risk_score"] for r in st.session_state.results) / total

        c1.metric("Total / कुल", total)
        c2.metric("Critical 🔴 / गंभीर", critical)
        c3.metric("High 🟠 / उच्च", high)
        c4.metric("Avg Risk / औसत जोखिम", f"{avg:.1f}")

        st.markdown("---")

        for r in st.session_state.results:
            risk = r["risk"]
            dna = r["dna"]
            ent = r["entities"]

            with st.expander(f"📋 {r['id']} | {risk['risk_emoji']} {risk['risk_level']} ({risk['risk_score']}/100) | DNA: {dna['dna_ids']['descriptive_id']}"):
                cA, cB = st.columns([3, 2])

                with cA:
                    st.markdown("**Complaint Text / शिकायत पाठ:**")
                    st.text(r["text"][:400])
                    st.markdown("**Extracted Entities / निकाली गई संस्थाएँ:**")
                    st.json(ent)

                with cB:
                    st.markdown("**Risk Breakdown / जोखिम विश्लेषण:**")
                    st.progress(int(risk["risk_score"]))
                    st.caption(f"Entity / संस्था: {risk['entity_score']}/40 | Deception / धोखा: {risk['deception_score']}/60")
                    st.markdown("**Risk Factors / जोखिम कारक:**")
                    for f in risk["factors"]:
                        st.warning(f"⚠ {f}")

# ============================================================
# PAGE: NEW COMPLAINT
# ============================================================
elif page == "📝 New Complaint / नई शिकायत":
        st.header("📝 Submit New Complaint / नई शिकायत दर्ज करें")

        comp_id = st.text_input("Complaint ID / शिकायत आईडी:", value=f"FIR-{len(st.session_state.results)+1:03d}")
        text = st.text_area("Complaint Text / शिकायत का पाठ:", height=250, placeholder="Yahan complaint paste karein / Paste complaint here...")

        if st.button("🔍 Analyze / विश्लेषण करें", type="primary", use_container_width=True):
            if not text.strip():
                st.error("Please enter text! / कृपया पाठ दर्ज करें!")
            else:
                with st.spinner("🧬 Running CHIMERA-X Analysis... / विश्लेषण चल रहा है..."):
                    result = full_analysis(text, comp_id)
                    st.session_state.results.append(result)
                    
                    save_path = os.path.join("sample_data", "sample_complaints.json")
                    try:
                        if os.path.exists(save_path):
                            with open(save_path, 'r', encoding='utf-8') as f:
                                existing_data = json.load(f)
                        else:
                            existing_data = []
                        existing_data.append({"complaint_id": comp_id, "complaint_text": text, "source": "live_test"})
                        with open(save_path, 'w', encoding='utf-8') as f:
                            json.dump(existing_data, f, indent=2)
                    except Exception as e:
                        pass
                
                # ⭐ बैलून्स (Confetti) आएंगे
                st.balloons()
                
                # ⭐ कस्टम एनिमेटेड सक्सेस पॉपअप
                success_html = """
                <div style="display: flex; flex-direction: column; align-items: center; justify-content: center; padding: 50px; font-family: system-ui, -apple-system, sans-serif;">
                    <style>
                        .checkmark-circle {
                            width: 100px; height: 100px; border-radius: 50%;
                            display: flex; align-items: center; justify-content: center;
                            background: #00C853; 
                            box-shadow: 0 10px 30px rgba(0, 200, 83, 0.4);
                            animation: popIn 0.6s cubic-bezier(0.175, 0.885, 0.32, 1.275) forwards;
                        }
                        .checkmark-svg {
                            width: 50px; height: 50px; fill: none; stroke: white; stroke-width: 4; 
                            stroke-linecap: round; stroke-linejoin: round;
                            stroke-dasharray: 60; stroke-dashoffset: 60; 
                            animation: draw 0.6s 0.4s ease forwards; 
                        }
                        .success-msg { 
                            margin-top: 30px; font-size: 28px; font-weight: bold; color: #00C853; text-align: center;
                            opacity: 0; animation: fadeIn 0.5s 0.8s ease forwards; 
                        }
                        .sub-msg { 
                            font-size: 16px; color: #888; text-align: center; margin-top: 10px;
                            opacity: 0; animation: fadeIn 0.5s 1.1s ease forwards;
                        }

                        @keyframes popIn { 
                            from { transform: scale(0); opacity: 0; } 
                            to { transform: scale(1); opacity: 1; } 
                        }
                        @keyframes draw { 
                            to { stroke-dashoffset: 0; } 
                        }
                        @keyframes fadeIn { 
                            to { opacity: 1; } 
                        }
                    </style>
                    
                    <div class="checkmark-circle">
                        <svg class="checkmark-svg" viewBox="0 0 24 24">
                            <polyline points="20 6 9 17 4 12"></polyline>
                        </svg>
                    </div>
                    <div class="success-msg">✅ Analysis Complete & Saved!<br>विश्लेषण पूर्ण और सेव हुआ!</div>
                    <div class="sub-msg">Redirecting to Dashboard...<br>डैशबोर्ड पर वापस जा रहे हैं...</div>
                </div>
                """
                
                # एनिमेशन दिखाओ
                st.markdown(success_html, unsafe_allow_html=True)
                
                # ⭐ 2.5 सेकंड रुको ताकि यूज़र एनिमेशन देख सके
                time.sleep(2.5)
                
                # फिर पेज रिफ्रेश करो (डैशबोर्ड पर वापस जाएगा)
                st.rerun()
# ============================================================
# PAGE: SCAM DNA LAB
# ============================================================
elif page == "🧬 Scam DNA Lab / स्कैम डीएनए लैब":
    st.header("🧬 Scam DNA Fingerprint Lab / स्कैम डीएनए फिंगरप्रिंट लैब")

    if not st.session_state.results:
        st.info("No data yet. / अभी तक कोई डेटा नहीं।")
    else:
        ids = [r["id"] for r in st.session_state.results]
        sel = st.selectbox("Select Complaint / शिकायत चुनें:", ids)
        r = next(x for x in st.session_state.results if x["id"] == sel)

        dna = r["dna"]
        vec = dna["dna_vector"]

        c1, c2 = st.columns(2)
        c1.metric("Hash ID / हैश आईडी", dna["dna_ids"]["hash_id"])
        c2.metric("Signature / सिग्नेचर", dna["dna_ids"]["descriptive_id"])

        st.markdown("---")
        st.subheader("Deception Signal Vector / धोखाधड़ी सिग्नल वेक्टर")

        colors = {"fear": "#FF6B6B", "authority": "#45B7D1", "urgency": "#FFD93D", "money_pressure": "#6BCB77", "isolation": "#9B59B6"}
        icons = {"fear": "😨", "authority": "👔", "urgency": "⏰", "money_pressure": "💰", "isolation": "🔒"}
        hindi_names = {"fear": "डर (Fear)", "authority": "अधिकारी (Authority)", "urgency": "तात्कालिकता (Urgency)", "money_pressure": "पैसों का दबाव (Money)", "isolation": "अकेलापन (Isolation)"}

        for signal, score in vec.items():
            c1, c2, c3 = st.columns([2, 5, 1])
            c1.markdown(f"**{icons.get(signal,'')} {hindi_names.get(signal, signal)}**")
            pct = int(score * 100)
            c2.markdown(
                f'<div style="background:#2a2a3a;border-radius:10px;height:24px;">'
                f'<div style="background:{colors.get(signal,"#FFF")};border-radius:10px;'
                f'height:24px;width:{pct}%;"></div></div>',
                unsafe_allow_html=True
            )
            c3.markdown(f"**{score:.3f}**")

        st.markdown("---")
        c1, c2, c3 = st.columns(3)
        c1.metric("Scam Category / स्कैम श्रेणी", dna["scam_category"])
        c2.metric("Confidence / विश्वास", f"{dna['category_confidence']:.0%}")
        c3.metric("Deception Strength / धोखा ताकत", f"{dna['overall_deception_strength']:.2f}")

# ============================================================
# PAGE: CRIME GRAPH (Fixed variable name bug)
# ============================================================
elif page == "🕸️ Crime Graph / अपराध ग्राफ":
    st.header("🕸️ Crime Correlation Graph / अपराध सहसंबंध ग्राफ")

    if not st.session_state.results:
        st.info("No data yet. / अभी तक कोई डेटा नहीं।")
    else:
        with st.spinner("Building graph... / ग्राफ बन रहा है..."):
            gdata = [{"complaint_id": r["id"], "entities": r["entities"]} for r in st.session_state.results]
            G = eng["graph"].build_graph(gdata)
            stats = eng["graph"].get_stats(G)

            c1, c2, c3 = st.columns(3)
            c1.metric("Nodes / नोड्स", stats["nodes"])
            c2.metric("Edges / किनारे", stats["edges"])
            c3.metric("Entity Types / प्रकार", len(stats["type_counts"]))

            if stats["type_counts"]:
                st.bar_chart(stats["type_counts"])

            filepath = eng["graph"].visualize(G)
            if filepath and os.path.exists(filepath):
                st.subheader("Interactive Graph / इंटरैक्टिव ग्राफ")
                st.info("💡 Drag nodes to explore. / एक्सप्लोर करने के लिए नोड्स को खींचें।")
                with open(filepath, 'r', encoding='utf-8') as f:
                    html_content = f.read()
                # ✅ FIXED: html_map → html_content
                st.iframe(srcdoc=html_content, height=650, scrolling=True)

# ============================================================
# PAGE: THREAT MAP (✅ FULLY FIXED)
# ============================================================
elif page == "🗺️ Threat Map / थ्रेट मैप":
    st.header("🗺️ Threat Geospatial Map / थ्रेट भौगोलिक मैप")
    st.caption("Scam locations plotted on Indian Map (OpenStreetMap) / भारतीय मानचित्र पर स्कैम स्थान")

    if not st.session_state.results:
        st.info("No data yet. / अभी तक कोई डेटा नहीं।")
    else:
        with st.spinner("Mapping threat locations... / थ्रेट स्थानों को मैप किया जा रहा है..."):
            geo = eng["geo"]
            
            c1, c2 = st.columns(2)
            c1.metric("Total Complaints / कुल शिकायतें", len(st.session_state.results))

            st.markdown("---")

            # ══════════════════════════════════════════════════
            # ✅ METHOD 1: streamlit-folium (BEST - No Errors)
            # ══════════════════════════════════════════════════
            if HAS_ST_FOLIUM:
                try:
                    folium_map, total_pins = geo.create_folium_map(st.session_state.results)
                    c2.metric("Locations Mapped / स्थान मैप किए गए", total_pins)

                    if total_pins > 0:
                        st.subheader("🇮🇳 Interactive Scam Map / इंटरैक्टिव स्कैम मैप")
                        st.info("💡 Click markers for details. / विवरण के लिए मार्कर्स पर क्लिक करें।")
                        
                        # ⭐ st_folium - Direct folium object, no HTML string
                        st_folium(
                            folium_map,
                            width=1100,
                            height=600,
                            returned_objects=[],
                            key="threat_map_main"
                        )
                    else:
                        c2.metric("Locations Mapped / स्थान मैप किए गए", 0)
                        st.warning("⚠️ No cities found in complaints text. / शिकायतों में कोई शहर नहीं मिला।")

                except Exception as e:
                    st.error(f"Map Error: {e}")
                    c2.metric("Locations Mapped / स्थान मैप किए गए", 0)

            # ══════════════════════════════════════════════════
            # ✅ METHOD 2: Fallback - iframe approach
            # ══════════════════════════════════════════════════
            else:
                filepath, total_pins = geo.generate_map(st.session_state.results)
                c2.metric("Locations Mapped / स्थान मैप किए गए", total_pins)

                if total_pins > 0:
                    st.subheader("🇮🇳 Interactive Scam Map / इंटरैक्टिव स्कैम मैप")
                    st.info("💡 Click markers for details. / विवरण के लिए मार्कर्स पर क्लिक करें।")
                    st.caption("💡 Better experience: `pip install streamlit-folium`")
                    
                    # ✅ iframe approach - NO delta path error
                    abs_path = os.path.abspath(filepath)
                    iframe_html = f'''
                    <iframe 
                        src="file:///{abs_path}" 
                        width="100%" 
                        height="600" 
                        style="border:2px solid #333;border-radius:10px;background:#1a1a2e;"
                    ></iframe>
                    '''
                    st.components.v1.html(iframe_html, height=630)
                else:
                    st.warning("⚠️ No cities found in complaints text. / शिकायतों में कोई शहर नहीं मिला।")

# ============================================================
# PAGE: CROSS LINKS
# ============================================================
elif page == "🔗 Cross Links / क्रॉस लिंक":
    st.header("🔗 Cross-Complaint Links / क्रॉस-शिकायत लिंक")

    if len(st.session_state.results) < 2:
        st.info("Need at least 2 complaints. / कम से कम 2 शिकायतों की आवश्यकता है।")
    else:
        linker = eng["linker"]
        linker.entity_map = {}
        linker.comp_entities = {}

        for r in st.session_state.results:
            linker.add_complaint(r["id"], r["entities"])

        report = linker.get_report()

        c1, c2 = st.columns(2)
        c1.metric("Total Complaints / कुल शिकायतें", report["total_complaints"])
        c2.metric("Clusters Found / क्लस्टर मिले", report["total_clusters"])

        st.markdown("---")
        st.subheader("Complaint Clusters / शिकायत क्लस्टर")
        for cl in report["clusters"]:
            with st.expander(f"📌 {cl['cluster_id']} — {cl['count']} linked complaints / जुड़ी शिकायतें"):
                st.write(f"**Complaint IDs / शिकायत आईडी:** {', '.join(cl['complaint_ids'])}")
                if cl["shared_entities"]:
                    st.write("**Shared Entities / साझा संस्थाएँ:**")
                    for e in cl["shared_entities"]:
                        st.code(e)

        if report["shared_entities"]:
            st.markdown("---")
            st.subheader("Shared Entities / साझा संस्थाएँ")
            for s in report["shared_entities"]:
                st.warning(f"**{s['entity']}** → found in / मिला: {', '.join(s['in_complaints'])}")

# ============================================================
# PAGE: ATTACK CHAIN
# ============================================================
elif page == "⛓️ Attack Chain / हमले की श्रृंखला":
    st.header("⛓️ Attack Chain Reconstruction / हमले की श्रृंखला पुनर्निर्माण")

    if not st.session_state.results:
        st.info("No data yet. / अभी तक कोई डेटा नहीं।")
    else:
        ids = [r["id"] for r in st.session_state.results]
        sel = st.selectbox("Select Complaint / शिकायत चुनें:", ids, key="ac_sel")
        r = next(x for x in st.session_state.results if x["id"] == sel)

        chain = r["chain"]
        for i, step in enumerate(chain):
            if step["detected"]:
                st.success(f"✅ **{step['stage']}** — {step['desc']}")
            else:
                st.info(f"⬜ **{step['stage']}** — {step['desc']}")

            if step["evidence"]:
                for ev in step["evidence"]:
                    st.caption(f"   → {ev}")

            if i < len(chain) - 1:
                st.markdown("<div style='text-align:center;font-size:1.5rem;'>⬇️</div>", unsafe_allow_html=True)

        detected = sum(1 for s in chain if s["detected"])
        st.metric("Chain Completeness / श्रृंखला पूर्णता", f"{detected}/{len(chain)}")

# ============================================================
# PAGE: AI INVESTIGATOR
# ============================================================
elif page == "🤖 AI Investigator / एआई जांचकर्ता":
    st.header("🤖 MEGA AI Investigator / मेगा एआई जांचकर्ता")
    st.caption("⚠️ 100% Offline & Secure Analysis / 100% ऑफलाइन और सुरक्षित विश्लेषण")

    if not st.session_state.results:
        st.info("No complaints analyzed yet. / अभी तक कोई शिकायत विश्लेषित नहीं।")
    else:
        ids = [r["id"] for r in st.session_state.results]
        sel = st.selectbox("Select Complaint for AI Analysis / एआई विश्लेषण के लिए शिकायत चुनें:", ids)
        r = next(x for x in st.session_state.results if x["id"] == sel)

        st.markdown(f"**Analyzing Complaint / शिकायत का विश्लेषण:** {r['id']}")
        st.text(r["text"][:300] + "...")

        if st.button("🧠 Generate MEGA AI Report / मेगा एआई रिपोर्ट बनाएं", type="primary", use_container_width=True):
            with st.spinner("🤖 CHIMERA-AI is analyzing... / विश्लेषण हो रहा है..."):
                try:
                    from ai_investigator import generate_mega_report
                    
                    @st.cache_data(ttl=3600)
                    def get_cached_ai_report(comp_id, text, entities, dna):
                        return generate_mega_report(text, entities, dna)
                    
                    ai_report = get_cached_ai_report(r["id"], r["text"], r["entities"], r["dna"])
                    
                    st.markdown("---")
                    st.markdown(ai_report)
                    
                    st.download_button(
                        "📥 Download AI Report / एआई रिपोर्ट डाउनलोड करें",
                        data=ai_report,
                        file_name=f"MEGA_AI_Report_{r['id']}.txt",
                        mime="text/plain"
                    )
                except Exception as e:
                    st.error(f"AI Error: {str(e)}")

# ============================================================
# PAGE: EXPORT
# ============================================================
elif page == "📤 Export / रिपोर्ट डाउनलोड":
    st.header("📤 Export Investigation Report / जांच रिपोर्ट निर्यात")

    if not st.session_state.results:
        st.info("No data to export. / निर्यात करने के लिए कोई डेटा नहीं।")
    else:
        report = {"complaints": []}

        for r in st.session_state.results:
            report["complaints"].append({
                "id": r["id"], "entities": r["entities"],
                "dna": r["dna"], "risk": r["risk"], "chain": r["chain"],
            })

        if len(st.session_state.results) >= 2:
            linker = eng["linker"]
            linker.entity_map = {}
            linker.comp_entities = {}
            for r in st.session_state.results:
                linker.add_complaint(r["id"], r["entities"])
            report["cross_links"] = linker.get_report()

        json_str = json.dumps(report, indent=2, default=str)

        st.subheader("Structured JSON Output / संरचित JSON आउटपुट")
        st.code(json_str, language="json")

        st.download_button(
            "📥 Download Full Report (JSON) / पूरी रिपोर्ट डाउनलोड करें",
            data=json_str,
            file_name="chimera_x_report.json",
            mime="application/json",
            use_container_width=True
        )

        st.markdown("---")
        st.subheader("📋 Human-Readable Summary / मानव-पठनीय सारांश")
        for r in st.session_state.results:
            st.markdown(
                f"**{r['id']}** | {r['risk']['risk_emoji']} {r['risk']['risk_level']} "
                f"({r['risk']['risk_score']}/100) | Category / श्रेणी: {r['dna']['scam_category']} | "
                f"DNA: {r['dna']['dna_ids']['descriptive_id']}"
            )

# ============================================================
# FOOTER
# ============================================================
st.markdown("---")
st.markdown("<p style='text-align:center;color:#555;font-size:0.8rem;'>"
            "CHIMERA-X Lite | Cyber Deception Intelligence System | साइबर धोखाधड़ी खुफिया प्रणाली<br>"
            "100% Offline & Secure / 100% ऑफलाइन और सुरक्षित</p>",
            unsafe_allow_html=True)