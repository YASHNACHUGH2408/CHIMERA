import urllib.request
import json

def generate_mega_report(text, entities, dna_result):
    payload = json.dumps({
        "model": "llama3",
        "prompt": f"""You are CHIMERA-AI, expert cyber crime analyst for India.
Analyze this complaint and give report in 5 sections:
### 1. Smart Entity Extraction
### 2. Scammer Profile  
### 3. Threat Intelligence (IOCs)
### 4. Investigation Steps
### 5. Victim Counseling

Complaint: {text}
Entities: {entities}
DNA: {dna_result}""",
        "stream": False
    }).encode()

    req = urllib.request.Request(
        "http://localhost:11434/api/generate",
        data=payload,
        headers={"Content-Type": "application/json"}
    )
    try:
        with urllib.request.urlopen(req, timeout=60) as resp:
            data = json.loads(resp.read())
            return data.get("response", "No response")
    except Exception as e:
        return f"❌ Ollama Error: {e}\n\nMake sure Ollama is running!"