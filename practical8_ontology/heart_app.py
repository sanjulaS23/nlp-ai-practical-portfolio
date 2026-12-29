# ============================================
# 💓  Heart Health Assistant — Streamlit UI
# ============================================

import streamlit as st
import re, subprocess
from owlready2 import *

# --------------------------------------------------
# 1️⃣  Load the ontology we created earlier
# --------------------------------------------------
onto = get_ontology("heart_ontology.owl").load()

# --------------------------------------------------
# 2️⃣  Symptom synonym map for fuzzy matching
# --------------------------------------------------
SYM_SYNONYMS = {
    "shortness of breath":["breathlessness","short of breath","breathing difficulty"],
    "chest pain":["chest discomfort","tight chest","pressure in chest"],
    "dizziness":["lightheaded","light-headed","vertigo"],
    "fatigue":["tired","tiredness","weakness"],
    "palpitations":["irregular heartbeat","fluttering","pounding heart"],
    "headache":["head pain","migraine"],
    "leg swelling":["ankle swelling","swollen legs","edema"],
    "blurred vision":["blurry sight","blurry vision","vision problem"],
    "heart murmur":["valve noise","murmur sound"]
}

def normalize(text):
    """simplify strings for comparison"""
    return re.sub(r'[^a-z0-9 ]', '', text.lower()).strip()

def match_symptom(symptom, text):
    """Return True if a symptom name or synonym appears in text"""
    s = normalize(symptom); t = normalize(text)
    if s in t:
        return True
    for k,alts in SYM_SYNONYMS.items():
        if s == normalize(k):
            if any(normalize(a) in t for a in alts+[k]):
                return True
    return False

# --------------------------------------------------
# 3️⃣  Ontology search for matching diseases
# --------------------------------------------------
def search_ontology(question):
    results=[]
    for cls in onto.Disease.subclasses():
        insts=list(cls.instances())
        if not insts:
            continue
        case = insts[0]
        matched=[s.name for s in case.has_symptom if match_symptom(s.name, question)]
        if matched:
            meds=", ".join([m.name for m in case.has_medication])
            results.append(f"Disease: {cls.name}; matched: {', '.join(matched)}; meds: {meds}")
    return results

# --------------------------------------------------
# 4️⃣  Run the local Qwen model with Ollama CLI
# --------------------------------------------------
def call_qwen(prompt, model="qwen:1.8b"):
    """
    Run Qwen locally using ollama CLI (no HTTP endpoint needed).
    Make sure you have installed ollama and pulled the model:
       ollama pull qwen:1.8b
    """
    try:
        process = subprocess.run(
            ["ollama", "run", model],
            input=prompt.encode("utf-8"),
            stdout=subprocess.PIPE,
            stderr=subprocess.PIPE,
            timeout=300
        )
        if process.returncode != 0:
            return f"⚠️ Ollama error:\n{process.stderr.decode('utf-8')}"
        return process.stdout.decode("utf-8", errors="ignore").strip()
    except FileNotFoundError:
        return "⚠️ Ollama CLI not found. Install it from https://ollama.ai"
    except Exception as e:
        return f"⚠️ Unexpected error:\n{e}"

# --------------------------------------------------
# 5️⃣  Combine ontology + LLM reasoning
# --------------------------------------------------
def heart_ai(question):
    """Search ontology and ask Qwen to explain results."""
    matches = search_ontology(question)
    context = "\n".join(matches) if matches else "No ontology hits found."
    prompt = f"""
User question: {question}
Ontology context:
{context}

Explain in plain everyday language what the symptoms might indicate,
typical diagnostic steps, and usual medication categories.
Do not provide individual medical advice.
"""
    reply = call_qwen(prompt)
    return context, reply

# --------------------------------------------------
# 6️⃣  Streamlit user interface
# --------------------------------------------------
st.set_page_config(page_title="Heart Health Assistant", page_icon="💓", layout="centered")

st.title("💓 Heart Health Assistant")
st.caption("Educational demo using an OWL ontology and a local Qwen LLM via Ollama CLI.")

user_input = st.text_area("Describe patient symptoms:",
    placeholder="e.g., breathlessness and tiredness with chest discomfort")

if st.button("Analyze"):
    with st.spinner("Analyzing..."):
        ctx, reply = heart_ai(user_input)
        st.subheader("Ontology Findings")
        st.code(ctx)
        st.subheader("AI Explanation")
        st.write(reply)

st.markdown("---")
st.caption("NOTE: This tool is for educational demonstration only and not medical advice.")
