"""Paramètres de l'application."""
import os

OLLAMA_URL = os.getenv("OLLAMA_URL", "http://localhost:11434")
DEFAULT_MODEL = "llama3.2"
DEFAULT_TEMPERATURE = 0.7
# Délai maximal (secondes) : (connexion, attente entre deux morceaux de réponse)
TIMEOUT = (5, 300)
DEFAULT_SYSTEM_PROMPT = (
    "Tu es un assistant utile et poli. Réponds en français, de façon claire "
    "et concise. Si tu ne connais pas la réponse, dis-le."
)
