"""Communication avec Ollama via son API HTTP."""
import json

import requests

import config


class OllamaError(Exception):
    """Erreur de communication avec Ollama."""


def _request(method, path, **kwargs):
    """Envoie une requête à Ollama et traduit les erreurs en OllamaError."""
    try:
        response = requests.request(
            method, config.OLLAMA_URL + path, timeout=config.TIMEOUT, **kwargs
        )
    except requests.ConnectionError as exc:
        raise OllamaError(
            "Impossible de joindre Ollama. Vérifiez qu'il est lancé (ollama serve)."
        ) from exc
    except requests.Timeout as exc:
        raise OllamaError("Ollama met trop de temps à répondre.") from exc
    except requests.RequestException as exc:
        raise OllamaError(f"Erreur de requête : {exc}") from exc

    if not response.ok:
        try:
            detail = response.json().get("error", response.text)
        except ValueError:
            detail = response.text
        raise OllamaError(f"Ollama a renvoyé une erreur {response.status_code} : {detail}")
    return response


def list_models():
    """Retourne les noms des modèles installés."""
    try:
        data = _request("GET", "/api/tags").json()
    except ValueError as exc:
        raise OllamaError("Réponse invalide d'Ollama.") from exc
    return [model["name"] for model in data.get("models", [])]


def chat_stream(model, messages, system_prompt="", temperature=config.DEFAULT_TEMPERATURE):
    """Génère la réponse du modèle morceau par morceau (streaming).

    `messages` est l'historique complet : l'API ne garde aucune mémoire,
    il faut donc le renvoyer à chaque question.
    """
    if system_prompt.strip():
        messages = [{"role": "system", "content": system_prompt}] + messages
    payload = {
        "model": model,
        "messages": messages,
        "stream": True,
        "options": {"temperature": temperature},
    }
    response = _request("POST", "/api/chat", json=payload, stream=True)

    done = False
    try:
        with response:
            for line in response.iter_lines():
                if not line:
                    continue
                chunk = json.loads(line)
                if "error" in chunk:
                    raise OllamaError(chunk["error"])
                yield chunk.get("message", {}).get("content", "")
                done = chunk.get("done", False)
    except (requests.RequestException, ValueError) as exc:
        raise OllamaError("La réponse a été interrompue.") from exc
    if not done:
        raise OllamaError("La réponse est incomplète.")
