# Assistant conversationnel avec Ollama

Assistant conversationnel qui utilise un modèle de langage exécuté en local avec Ollama.
Interface Streamlit, communication par l'API HTTP d'Ollama.

## Fonctionnalités
- Conversation avec historique
- Choix du modèle, prompt système, température
- Nouvelle conversation
- Réponses affichées progressivement (streaming)
- Export de la conversation en TXT
- Gestion des erreurs (Ollama arrêté, modèle absent, réponse interrompue)
- Version terminal (`cli.py`)

## Installation
1. Installer Python 3.9 ou plus et [Ollama](https://ollama.com/download).
2. Télécharger le modèle et le tester :
```bash
ollama pull llama3.2
ollama run llama3.2
```
3. Installer le projet :
```bash
git clone https://github.com/VOTRE_NOM/mini-projet-llm-ollama.git
cd mini-projet-llm-ollama
python -m venv .venv
source .venv/bin/activate      # Windows : .venv\Scripts\activate
pip install -r requirements.txt
```

## Exécution
```bash
streamlit run app.py   # interface web : http://localhost:8501
python cli.py          # version terminal
```
Si Ollama n'est pas déjà lancé : `ollama serve`.

## Modèle utilisé : Llama 3.2 (3B)
| Caractéristique | Valeur |
|---|---|
| Éditeur | Meta |
| Paramètres | environ 3 milliards |
| Taille du téléchargement | environ 2 Go |
| Contexte maximal du modèle | 128 000 tokens (Ollama en utilise moins par défaut) |
| Français | pris en charge |
| Licence | Llama 3.2 Community License |

À vérifier avec `ollama show llama3.2`.

## Essais réalisés
| Question posée | Observation |
|---|---|
| À compléter | À compléter |

## Structure
- `app.py` : interface Streamlit
- `cli.py` : version terminal
- `llm.py` : appels à l'API Ollama (`/api/tags`, `/api/chat`)
- `config.py` : paramètres
- `utils/history.py` : historique et export

## Capture d'écran
![Interface](screenshots/interface.png)
