"""Version terminal de l'assistant (partie 2 du sujet)."""
import config
from llm import OllamaError, chat_stream
from utils.history import add_message, to_text


def main():
    history = []
    print("Commandes : /historique, /reset, /quitter")
    while True:
        try:
            question = input("\nVous : ").strip()
        except (EOFError, KeyboardInterrupt):
            break
        if question == "/quitter":
            break
        if question == "/reset":
            history.clear()
            print("Conversation réinitialisée.")
            continue
        if question == "/historique":
            print(to_text(history) or "Historique vide.")
            continue
        if not question:
            continue

        messages = history + [{"role": "user", "content": question}]
        answer = ""
        print("Assistant : ", end="", flush=True)
        try:
            for piece in chat_stream(config.DEFAULT_MODEL, messages, config.DEFAULT_SYSTEM_PROMPT):
                print(piece, end="", flush=True)
                answer += piece
        except OllamaError as error:
            print(f"\n[Erreur] {error}")
            continue
        print()
        add_message(history, "user", question)
        add_message(history, "assistant", answer)


if __name__ == "__main__":
    main()
