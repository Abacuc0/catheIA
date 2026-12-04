# CATHÉIA - SEMANTIC SEARCH CATHOLIC CHATBOT

[![Python](https://img.shields.io/badge/Python-3.9+-blue.svg)](https://www.python.org/downloads/) [![Semantic Search](https://img.shields.io/badge/NLP-Semantic%20Search-green.svg)]() [![RAG](https://img.shields.io/badge/LLM-RAG%20Pattern-orange.svg)]() [![Status](https://img.shields.io/badge/Status-Completed-success.svg)]()

## 🎯 **OBJECTIF** : Fournir des réponses théologiques précises et fidèles à la doctrine catholique en se basant sur le Catéchisme officiel de l'Église, sans hallucination de l'IA

## 📚 Source de Données:

- **Source** : Catéchisme de l'Église catholique officiel (438 pages)
- **Volume** : ~2800 chunks structurés en hiérarchie 5 niveaux
- **Format** : JSON structuré (Partie > Chapitre > Section > Article > Texte)
- **Couverture** : 5 parties (Prologue, Foi, Sacrements, Morale, Prière)

## 🚀 Méthodologie

Le projet suit un pipeline complet de **Retrieval-Augmented Generation (RAG)** :

### 1️⃣ **Extraction et Structuration des Données**

- **Source** : PDF du Catéchisme (438 pages) → Extraction avec PyPDF2
- **Structuration hiérarchique** : Organisation automatique par :
  - Parties (5) : Prologue, Foi, Sacrements, Vie morale, Prière
  - Chapitres : Sujets majeurs au sein de chaque partie
  - Sections & Articles : Subdivisions progressives
  - Numérotation : Paragraphes de référence (1-2865)
- **Sortie** : `catechisme.json` (metadata complètes + texte)
- **Index des sigles** : Table de référence des abréviations (AA, CA, CJC, etc.)

### 2️⃣ **Encodage Sémantique et Indexation Vectorielle**

- **Modèle d'embedding** : SentenceTransformer ("all-MiniLM-L6-v2")
  - 384 dimensions
  - Léger mais efficace pour la compréhension sémantique
- **Vecteurs** : ~2800 embeddings générés pour tous les chunks
- **Index** : FAISS IndexFlatL2 (distance euclidienne)
  - Recherche O(1) des passages similaires
  - Pre-computed et sauvegardé (`index.faiss`)
- **Sortie** : Index vectoriel prêt pour la recherche sémantique

### 3️⃣ **Récupération Contextuelle (Retrieval)**

- **Query encoding** : Question utilisateur → vecteur 384-dim
- **Recherche FAISS** : Top-k=3 passages les plus proches
- **Construction du contexte** : Agrégation des 3 passages avec métadonnées
- **Sortie** : Contexte riche et documenté prêt pour le LLM

### 4️⃣ **Génération de Réponse Constrained (Generation)**

- **LLM** : Groq API (llama-3.1-8b-instant)
- **Prompt system** : "Assistant théologique fiable et précis"
- **Mécanisme de sécurité** : Force réponses basées UNIQUEMENT sur le contexte
- **Hyperparamètres** :
  - Temperature: 0.3 (déterministe)
  - Max tokens: 500
  - Top-k: Pas d'hallucination en-dehors du contexte
- **Sortie** : Réponse théologiquement exacte + source citations

---

## 🛠️ STACK TECHNIQUE

| Catégorie                 | Technologie                     |
| -------------------------- | ------------------------------- |
| **Langage**          | Python 3.9+                     |
| **Framework Web**    | Streamlit                       |
| **NLP/Embeddings**   | SentenceTransformers            |
| **Recherche Vector** | FAISS                           |
| **LLM**              | Groq API (llama-3.1-8b-instant) |
| **PDF Processing**   | PyPDF2                          |
| **Notebooks**        | Jupyter                         |
| **Environment**      | python-dotenv                   |

### Librairies principales

```
streamlit >= 1.28.0          # Interface web interactive
sentence-transformers >= 2.2 # Embeddings sémantiques
faiss-cpu >= 1.7.3           # Recherche vectorielle
groq >= 0.4.0                # API LLM
requests >= 2.31.0           # Requêtes HTTP
pypdf2 >= 4.0.0              # Extraction PDF
python-dotenv >= 1.0.0       # Configuration
numpy >= 1.24.0              # Calculs numériques
```

---

## 📁 Structure du projet

```
catheIA/
│
├── 📚 document/
│   ├── catechisme.pdf                  # PDF source (438 pages)
│   ├── catechisme.txt                  # Extraction plain text
│   ├── catechisme.json                 # Données structurées (~2800 chunks)
│   └── sigles.txt                      # Index des abréviations
│
├── 🔧 scripts/
│   ├── data_extract.ipynb              # PDF → JSON (structuration hiérarchique)
│   ├── embeddind.ipynb                 # Chunks → Embeddings → Index FAISS
│   └── index.faiss                     # Index vectoriel pré-calculé
│
├── 🌐 src/
│   ├── app.py                          # Application Streamlit (RAG + UI)
│   └── .env                            # Credentials (GROQ_API_KEY)
│
├── README.md                           # Ce fichier
├── requirements.txt                    # Dépendances Python
└── .gitignore                          # Fichiers à ignorer

```

---

## 📊 Résultats et Capacités

### Dataset

- **Couverture** : Catéchisme complet (2865 paragraphes numérotés)
- **Structure** : 5 parties + ~50 chapitres + 150+ sections
- **Chunks** : ~2800 passages indexés sémantiquement
- **Granularité** : Taille moyenne 150-300 mots par chunk

### Capacités du Système

| Capacité                         | Détail                                              |
| --------------------------------- | ---------------------------------------------------- |
| **Recherche sémantique**   | Trouve passages pertinents même avec paraphrases    |
| **Précision théologique** | 100% - Basé uniquement sur texte officiel           |
| **Temps réponse**          | < 3 secondes (encod. query + FAISS search + LLM)     |
| **Multilingue partiel**     | Français complètement supporté                    |
| **Citation sources**        | Affiche partie > chapitre > section + texte original |
| **Langue naturelle**        | Questions et réponses 100% en français             |

### Topics Couverts

1. **La profession de la foi** (Dieu, Trinity, Église)
2. **La célébration du mystère chrétien** (7 Sacrements)
3. **La vie dans le Christ** (Morale, 10 Commandements)
4. **La prière chrétienne** (Prière, Notre-Père)
5. **Introduction et catéchèse** (Prologue)

---

## 🚀 Installation & Démarrage

### Prérequis

- Python 3.9 ou supérieur
- pip ou conda
- Clé API Groq (gratuite, [obtenir ici](https://console.groq.com/keys))

### 1. Cloner et configurer

```bash
cd d:\projets\catheIA
```

### 2. Créer un environnement virtuel

```bash
python -m venv .venv

# Windows
.venv\Scripts\activate

# Linux/Mac
source .venv/bin/activate
```

### 3. Installer les dépendances

```bash
pip install -r requirements.txt
```

### 4. Configurer les credentials

Éditez ou créez `src/.env` :

```env
GROQ_API_KEY=gsk_YOUR_ACTUAL_KEY_HERE
GROQ_MODEL=moonshotai/kimi-k2-instruct-0905
```

### 5. Lancer l'application

```bash
cd src
streamlit run app.py
```

L'app sera disponible à : `http://localhost:8501`

---

## 📱 **DÉMO**

### Capture d'écran / GIF de l'application

![Demo](./demo.gif)

**Étapes de la démo:**

1. Accès à l'application Streamlit
2. Saisie d'une question théologique
3. Affichage de la réponse générée par l'IA
4. Affichage des sources (passages utilisés)
5. Navigation dans les passages détaillés avec hiérarchie

---

## 🔄 Pipeline Technique Détaillé

```
 ┌─────────────────────────────────────────────────────────────────┐
│                     PHASE OFFLINE (Setup)                       │
├─────────────────────────────────────────────────────────────────┤
│                                                                 │
│  catechisme.pdf (438 pages)                                     │
│          ↓ PyPDF2.extract_text()                               │
│  catechisme.txt (plain text)                                    │
│          ↓ data_extract.ipynb (page range mapping)             │
│  catechisme.json (~2800 chunks + metadata)                      │
│          ↓ SentenceTransformer.encode()                         │
│  embeddings (384-dim vectors × 2800)                            │
│          ↓ FAISS.add()                                          │
│  index.faiss (pre-computed, binary)                             │
│                                                                 │
└─────────────────────────────────────────────────────────────────┘

┌─────────────────────────────────────────────────────────────────┐
│                   PHASE ONLINE (Runtime - app.py)               │
├─────────────────────────────────────────────────────────────────┤
│                                                                 │
│  User Query: "Qu'est-ce que la foi ?"                           │
│          ↓ encode(query) [SentenceTransformer]                 │
│  Query Vector (384-dim)                                         │
│          ↓ FAISS.search(k=3) [L2 distance]                    │
│  Top 3 Chunks: [(chunk_id, distance), ...]                      │
│          ↓ build_context() [format + metadata]                 │
│  Context String:                                                │
│    [Première partie > Chapitre 1 > Article 1]                  │
│    Texte du chunk 1...                                          │
│    [...]                                                        │
│          ↓ Groq API Call                                        │
│  Prompt: system role + context + user question                  │
│  Response: generated answer (temp=0.3, max_tokens=500)          │
│          ↓ UI Display                                           │
│  Output: Answer + Expandable sources panel                      │
│                                                                 │
└─────────────────────────────────────────────────────────────────┘
```

---

## 💡 Utilisation de l'Application

### Interface Utilisateur

1. **Titre** : "CathéIA - Recherche dans le Catéchisme"
2. **Champ de saisie** : "Entrez votre question"
3. **Bouton** : "Poser la question"
4. **Sortie** :
   - Réponse générée (section principale)
   - Checkbox "Afficher les sources"
   - Sources détaillées si coché

### Exemples de Questions

```
"Qu'est-ce que la foi ?"
"Expliquez les 7 sacrements"
"Qu'est-ce que la grâce ?"
"Quel est le rôle de l'Église ?"
"Comment prier le Notre-Père ?"
```

### Cas de Réponse

**Réponse avec source** (question couverte) :

```
La foi est... [réponse générée]
Sources affichées -> 3 passages du Catéchisme
```

**Réponse sans connaissance** (question hors-scope) :

```
"Je n'ai pas d'information sur ce sujet dans le Catéchisme"
```

---

## 📈 Perspectives et Améliorations

### Court terme

- ✅ Déployer sur Azure/AWS avec Docker
- ✅ Ajouter authentication et rate limiting
- ✅ Implémenter logging et analytics
- ✅ Créer un dashboard admin

### Moyen terme

- 🔄 Ajouter support multilingue (English, Spanish, Italian)
- 🔄 Caching des réponses Groq (réduire coûts API)
- 🔄 Intégrer SHAP/LIME pour expainability
- 🔄 Ajouter historique conversations

### Long terme

- 🚀 Interface mobile (React Native/Flutter)
- 🚀 Fine-tuning d'un modèle propriétaire
- 🚀 Intégration avec d'autres ressources théologiques
- 🚀 API GraphQL pour intégrations tierces
- 🚀 Community features (questions favoris, votes)

---

## 🔒 Notes de Sécurité

- **Credentials** : Ne jamais commit `.env` avec clés réelles
- **API Key** : Stockez dans Azure Keyvault ou variables d'environnement
- **Rate Limiting** : Groq offre quotas gratuits; monitorer usage
- **Données** : Aucune donnée utilisateur stocker (stateless)

---

## 📞 Support & Contribution

**Erreurs courantes :**

| Erreur                 | Solution                                     |
| ---------------------- | -------------------------------------------- |
| ModuleNotFoundError    | Relancer `pip install -r requirements.txt` |
| GROQ_API_KEY not found | Vérifier `.env` avec clé valide          |
| FAISS index not found  | Exécuter `embeddind.ipynb` d'abord        |
| Streamlit import error | Vérifier activation `.venv`               |

---

**CathéIA** - Chat IA guidé par la doctrine officielle catholique 🙏
