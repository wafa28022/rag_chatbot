# AI Engineer Notebook — rag-chatbot

Fiche de révision. Format par concept : **Définition → Pourquoi → Exemple → Erreur fréquente → Question d'entretien**

---

## 1. Ollama

**Définition** : logiciel qui fait tourner des LLM en local sur ta machine (télécharge, gère la mémoire, expose une API).

**Pourquoi on l'utilise** : on n'appelle pas Llama 3.2 directement — il n'existe pas de "fichier exécutable" simple pour un LLM brut. Ollama gère le chargement du modèle, l'optimisation mémoire/GPU, et expose une interface simple (CLI + API locale).

**Analogie** : Ollama = lecteur vidéo (VLC), Llama 3.2 = le film.

**Erreur fréquente** : confondre `model="ollama"` et `model="llama3.2"`. Ollama n'est pas un modèle, c'est le serveur qui héberge les modèles.

**Question d'entretien** : "Quelle est la différence entre un modèle LLM et un serveur d'inférence comme Ollama ?"

---

## 2. Bibliothèque Python `ollama`

**Définition** : client Python qui envoie des requêtes HTTP au serveur Ollama local (qui tourne en arrière-plan).

**Pourquoi** : un script Python ne peut pas taper des commandes dans un terminal séparé. Il a besoin d'un client pour communiquer avec le serveur Ollama via son API.

**Flux** :
```
Python → bibliothèque ollama → serveur Ollama (local) → modèle Llama 3.2
```

**Installation** : `pip install ollama`

---

## 3. `chat()` et le format `messages`

**Définition** : fonction qui envoie une conversation (liste de messages) au modèle et retourne sa réponse.

```python
response = chat(
    model="llama3.2",
    messages=[{"role": "user", "content": question}],
)
```

**Pourquoi une liste `messages`** : c'est le protocole standard utilisé par (presque) tous les LLM modernes (OpenAI, Anthropic, Ollama...). Une liste permet de représenter tout un historique de conversation, pas juste une question isolée.

**Pourquoi `"role": "user"`** : chaque message a un rôle (`user`, `assistant`, `system`) pour que le modèle sache qui parle. Ça permettra plus tard d'ajouter un `system` prompt et l'historique (`assistant`).

**Pourquoi `response["message"]["content"]`** : la réponse complète contient des métadonnées (modèle utilisé, durée, tokens...). On extrait uniquement le texte utile — le reste ne sert à rien pour l'utilisateur final.

**Erreur fréquente** : oublier que `response` est un dict imbriqué et essayer de l'utiliser directement comme string.

**Question d'entretien** : "Pourquoi les API de chat utilisent-elles une liste de messages avec des rôles plutôt qu'une simple string ?"

---

## 4. Architecture `app/` vs `src/`

**Définition** :
- `app/` → interface utilisateur (Streamlit)
- `src/` → logique métier (LLM, RAG, services...)

**Pourquoi** : séparation des responsabilités. L'UI ne devrait jamais contenir de logique métier — ça rend le code testable, réutilisable, et compréhensible même si on change d'UI plus tard (ex: Streamlit → FastAPI).

**Erreur fréquente** : laisser `main.py` grossir avec de la logique métier (construction de prompts, gestion d'historique...). Signal d'alarme : si `main.py` dépasse ~50-80 lignes, il fait probablement trop de choses.

---

## 5. Pattern Service (`ChatService`)

**Définition** : classe qui encapsule la logique de communication avec le LLM, entre l'UI et `llm.py`.

```python
class ChatService:
    def generate_response(self, messages: list[dict]) -> str:
        return ask_llm(messages)
```

**Pourquoi une classe et pas une fonction simple** : aujourd'hui elle n'a pas d'état, mais elle va bientôt porter de la config (`system_prompt`, `retriever`, `max_history`...). Une classe permet de stocker cet état dans `__init__` sans casser l'interface publique.

**Pourquoi pas des `@staticmethod`** : ça reviendrait à perdre l'intérêt d'un objet qui transporte sa propre configuration.

**Principe clé** : *Single Responsibility Principle* — chaque classe a une seule raison de changer. `ChatService` = orchestrer la réponse. `HistoryManager` (à venir) = gérer l'historique. `llm.py` = parler au modèle.

**Question d'entretien** : "Pourquoi encapsuler l'appel LLM dans un service plutôt que l'appeler directement depuis l'UI ?"

---

## 6. Composants Streamlit pour chatbot

| Composant | Rôle |
|---|---|
| `st.text_input()` | champ de saisie simple (version basique) |
| `st.chat_input()` | champ de saisie stylé pour chat, se vide après envoi |
| `st.chat_message(role)` | affiche une bulle de conversation façon ChatGPT |
| `st.session_state` | mémoire persistante entre les interactions (sinon Streamlit "oublie" tout à chaque re-run) |

**Pourquoi `session_state`** : Streamlit réexécute tout le script à chaque interaction utilisateur. Sans `session_state`, l'historique de conversation serait perdu à chaque message.

---

## 7. Prochaine étape prévue : `HistoryManager`

**Pourquoi séparé de `ChatService`** : `ChatService` ne doit pas gérer le stockage de l'historique — ce n'est pas sa responsabilité. `HistoryManager` s'en charge seul (Single Responsibility, encore).

---

## 8. Déploiement avec Ollama

**Local (gratuit)** : Ollama + Streamlit + Docker sur ta machine → 0 €.

**Serveur cloud gratuit (Render, Railway, Vercel)** : généralement impossible — pas assez de RAM, pas de support pour faire tourner Ollama.

**Solution pour montrer le projet à un recruteur** : deux versions — une version "Docker + Ollama" pour le code source (portfolio), et une version démo déployée branchée sur une API cloud (OpenAI ou autre) si besoin d'un lien partageable.

---

## Roadmap globale (18-21 jours)

| Phase | Jours | Contenu |
|---|---|---|
| 1 — Chatbot | 1-5 | Ollama, Streamlit, ChatService, historique, prompt système |
| 2 — RAG | 6-12 | Chargement PDF, chunking, embeddings, FAISS, retriever, pipeline RAG |
| 3 — Pro | 13-18 | Docker, config avancée, logging, tests, README, déploiement |

*Tu es actuellement Jour 2, en train de finaliser `ChatService`.*

******


st.session_state

Définition : Dictionnaire persistant entre les reruns de Streamlit.

Pourquoi ? Conserver l'état de l'application (historique, paramètres, etc.).

Erreur fréquente : Ajouter des données avant de vérifier qu'elles existent (None).

st.chat_input

Définition : Champ de saisie conçu pour les applications de chat.

À retenir : Il remplace st.text_input() dans un chatbot et n'a pas besoin d'un bouton.

st.chat_message

Définition : Composant Streamlit qui affiche un message sous forme de bulle de conversation.

st.rerun

Définition : Relance immédiatement le script Streamlit.

Pourquoi ? Rafraîchir l'interface après une modification de st.session_state.


*****

🎓 Nouvelle fiche de révision
PDFLoader
Définition

Composant chargé d'extraire le texte brut d'un document PDF.

Responsabilité

Uniquement :

PDF

↓

Texte

Entrée
pdf_path: str

Sortie
str

Pourquoi une classe ?

Parce qu'on pourra facilement ajouter :

plusieurs formats de fichiers,
des options d'extraction,
de la configuration.

****


📒 AI_Engineering_Notebook.md

Voici ce que je te conseille d'ajouter.

Sprint 4 - PDF Loader
Qu'est-ce qu'un Loader ?
Définition

Un Loader est un composant chargé de lire une source de données (PDF, Word, CSV, Base de données...) et de la convertir dans un format exploitable par l'application.

Exemple :

PDF
   │
   ▼
PDFLoader
   │
   ▼
Texte

Le Loader ne fait qu'une seule chose : charger les données.

Principe SRP (Single Responsibility Principle)

Chaque composant doit avoir une seule responsabilité.

Exemple :

PDFLoader

Responsabilité :

PDF → Texte

Il ne doit jamais :

créer des embeddings
faire des recherches
appeler le LLM
Pourquoi utiliser une classe ?

Au lieu de :

load_pdf(path)

on préfère

loader = PDFLoader()

text = loader.load(path)

Pourquoi ?

plus facilement extensible
plusieurs méthodes possibles
configuration future
architecture orientée objet
Sprint 5 - Chunking
Pourquoi découper un document ?

Les LLM ont une limite de contexte.

On ne peut pas envoyer un PDF de 300 pages directement.

On découpe donc le document en petits morceaux.

Chunk

Un chunk est un morceau de texte.

Exemple :

Chunk 1

Python...

-------------

Chunk 2

Machine Learning...
Chunk Size

Détermine la taille d'un morceau.

Exemple

chunk_size = 500

Plus il est grand :

plus il contient de contexte

Mais :

plus il est coûteux
Chunk Overlap

Permet de partager une partie du texte entre deux chunks.

Exemple :

Chunk 1

ABCDE

Chunk 2

DEFGH

Les lettres

DE

sont présentes dans les deux chunks.

Pourquoi l'overlap est important ?

Sans overlap :

Une phrase peut être coupée.

Le Retriever peut retrouver seulement une moitié de l'information.

Avec overlap :

Les informations importantes apparaissent dans plusieurs chunks.

La qualité du RAG augmente.

Formule

Le déplacement entre deux chunks est :

step = chunk_size - chunk_overlap
TextChunker

Responsabilité :

Texte

↓

Liste de chunks

Entrée :

text: str

Sortie :

list[str]
Architecture actuelle
PDF

↓

PDFLoader

↓

Texte

↓

TextChunker

↓

Liste de chunks
Concept important

Toujours séparer les responsabilités.

PDFLoader

↓

TextChunker

↓

EmbeddingModel

↓

VectorStore

↓

Retriever

↓

ChatService

Chaque composant fait une seule chose.

🏗️ Maintenant, on attaque le cœur du RAG

Tu pourrais penser qu'on va directement créer FAISS.

❌ Pas encore.

Il manque une brique essentielle.

Texte

↓

Vecteur
Sprint 6 : Les Embeddings

C'est probablement le concept le plus important de tout le projet.

Avant d'écrire une seule ligne de code, je veux que tu comprennes ce qui se passe.

Imagine

Ton PDF contient :

Python est un langage de programmation.

Tu poses :

Qu'est-ce que Python ?

Comment FAISS peut-il savoir que ces deux phrases parlent de la même chose ?

Il ne comprend pas le français.

Pour lui :

Python est un langage

et

Qu'est-ce que Python ?

sont juste des chaînes de caractères.

Le problème

Un ordinateur ne comprend pas le sens.

Il comprend uniquement des nombres.

Donc il faut transformer :

Python est un langage

en quelque chose comme :

[0.12,
-0.84,
0.55,
...
0.17]

Cette liste de nombres s'appelle un embedding.

Pourquoi ?

Parce qu'en mathématiques, on peut mesurer la distance entre deux vecteurs.

Deux phrases qui parlent du même sujet auront des vecteurs proches.

Deux phrases sans rapport auront des vecteurs éloignés.

C'est grâce à cela que le RAG retrouve les passages pertinents.


*****


Vector Store
Définition

Un Vector Store est un composant qui stocke des embeddings et permet d'effectuer une recherche par similarité.

Responsabilité
Embeddings

↓

Stockage

↓

Recherche
Pourquoi FAISS ?

FAISS est optimisé pour rechercher rapidement les vecteurs les plus proches.

Pourquoi conserver self.chunks ?

FAISS retourne les indices des vecteurs, pas le texte.

On utilise ces indices pour retrouver les chunks correspondants.

Pourquoi self.index = None ?

Parce que l'index n'existe pas tant que les embeddings n'ont pas été ajoutés.

*******


