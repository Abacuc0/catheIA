import streamlit as st
import json
import faiss
import numpy as np
from sentence_transformers import SentenceTransformer
import requests
import os
from dotenv import load_dotenv

# ==============================
# 🔐 ENV VARIABLES
# ==============================

load_dotenv()

groq_api_key = os.getenv("GROQ_API_KEY")
groq_model = os.getenv("GROQ_MODEL", "llama-3.1-8b-instant")

if not groq_api_key:
    st.error("Clé API Groq non trouvée. Ajoute GROQ_API_KEY dans ton .env")
    st.stop()

# ==============================
#  CHARGEMENT DATA
# ==============================

@st.cache_resource
def load_data():
    with open("../document/catechisme.json", "r", encoding="utf-8") as f:
        chunks = json.load(f)

    model = SentenceTransformer("all-MiniLM-L6-v2")
    index = faiss.read_index("../scripts/index.faiss")

    return chunks, model, index

chunks, model, index = load_data()

# ==============================
#  RETRIEVAL
# ==============================

def search(query, k=3):
    q_emb = model.encode([query])
    distances, indices = index.search(np.array(q_emb), k)
    return [chunks[i] for i in indices[0]]

# ==============================
#  CONTEXTE
# ==============================

def build_context(results):
    context = ""

    for r in results:
        context += f"""
[{r.get('partie', '')} > {r.get('chapitre', '')} > {r.get('section', '')}]

{r['text']}

"""

    return context.strip()

# ==============================
#  LLM (GROQ)
# ==============================

def generate_answer(query, context):
    prompt = f"""
Vous êtes un assistant théologique basé sur le Catéchisme de l'Église catholique.

Répondez UNIQUEMENT à partir du contexte fourni.
Si l'information n'est pas dans le contexte, dites clairement : "Je ne sais pas".

Citez les passages utilisés si possible.

Question :
{query}

Contexte :
{context}
"""

    try:
        response = requests.post(
            "https://api.groq.com/openai/v1/chat/completions",
            headers={
                "Authorization": f"Bearer {groq_api_key}",
                "Content-Type": "application/json",
            },
            json={
                "model": groq_model,
                "messages": [
                    {"role": "system", "content": "Assistant théologique fiable et précis."},
                    {"role": "user", "content": prompt}
                ],
                "temperature": 0.3,
                "max_tokens": 500,
            },
            timeout=30,
        )

        if response.status_code == 200:
            data = response.json()
            return data["choices"][0]["message"]["content"]

        return f"Erreur Groq : {response.status_code}\n{response.text}"

    except Exception as e:
        return f"Erreur : {str(e)}"

# ==============================
# 🖥️ UI STREAMLIT
# ==============================

st.set_page_config(page_title="CathéIA", layout="wide")

st.title("📖 CathéIA — Chatbot du Catéchisme")

st.markdown("""
Pose une question sur la doctrine chrétienne.  
L’IA répond uniquement à partir du Catéchisme.
""")

query = st.text_input("💬 Ta question :", placeholder="Ex: Qu'est-ce que la foi ?")

if st.button("🔍 Poser la question"):

    if not query:
        st.warning("Veuillez entrer une question.")
    else:
        with st.spinner("Recherche en cours..."):

            results = search(query)
            context = build_context(results)
            answer = generate_answer(query, context)

        st.subheader("Réponse")
        st.write(answer)

        # ==============================
        #  SOURCES
        # ==============================

        with st.expander("📚 Voir les sources utilisées"):
            st.text_area("Contexte brut", context, height=300)

            for i, r in enumerate(results, 1):
                st.markdown(f"### Passage {i}")
                st.write(f"**Partie :** {r.get('partie', 'N/A')}")
                st.write(f"**Chapitre :** {r.get('chapitre', 'N/A')}")
                st.write(f"**Section :** {r.get('section', 'N/A')}")
                st.write(r["text"])
                st.divider()

# ==============================
# FOOTER
# ==============================

st.markdown("""
---
 Propulsé par FAISS + SentenceTransformers + API Groq
""")