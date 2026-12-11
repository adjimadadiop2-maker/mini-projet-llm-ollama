"""Gestion de l'historique d'une conversation."""

ROLE_NAMES = {"user": "Vous", "assistant": "Assistant"}


def add_message(history, role, content):
    """Ajoute un message ('user' ou 'assistant') à l'historique."""
    history.append({"role": role, "content": content})


def to_text(history):
    """Convertit l'historique en texte pour l'export TXT."""
    return "\n\n".join(
        f"{ROLE_NAMES[m['role']]} : {m['content']}" for m in history
    )
