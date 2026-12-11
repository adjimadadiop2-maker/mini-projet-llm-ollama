"""Interface Streamlit de l'assistant conversationnel."""
import streamlit as st

import config
from llm import OllamaError, chat_stream, list_models
from utils.history import add_message, to_text

st.set_page_config(page_title="Assistant LLM local", page_icon="🤖")
st.title("🤖 Assistant conversationnel local")

# L'état de session conserve l'historique entre deux rafraîchissements
if "history" not in st.session_state:
    st.session_state.history = []

with st.sidebar:
    st.header("Paramètres")
    try:
        models = list_models()
    except OllamaError as error:
        st.error(str(error))
        st.stop()
    if not models:
        st.warning(f"Aucun modèle installé. Lancez : ollama pull {config.DEFAULT_MODEL}")
        st.stop()

    default = next(
        (i for i, name in enumerate(models) if name.startswith(config.DEFAULT_MODEL)), 0
    )
    model = st.selectbox("Modèle", models, index=default)
    temperature = st.slider("Température", 0.0, 1.5, config.DEFAULT_TEMPERATURE, 0.1)
    system_prompt = st.text_area("Prompt système", config.DEFAULT_SYSTEM_PROMPT, height=150)

    if st.button("Nouvelle conversation", use_container_width=True):
        st.session_state.history = []
        st.rerun()

for message in st.session_state.history:
    with st.chat_message(message["role"]):
        st.markdown(message["content"])

question = st.chat_input("Posez votre question...")
if question:
    with st.chat_message("user"):
        st.markdown(question)
    messages = st.session_state.history + [{"role": "user", "content": question}]
    with st.chat_message("assistant"):
        try:
            answer = st.write_stream(
                chat_stream(model, messages, system_prompt, temperature)
            )
        except OllamaError as error:
            st.error(str(error))
        else:
            # L'échange n'est enregistré que si la réponse est complète
            add_message(st.session_state.history, "user", question)
            add_message(st.session_state.history, "assistant", answer)

# Placé après la réponse pour que l'export contienne le dernier échange
if st.session_state.history:
    st.sidebar.download_button(
        "Exporter en TXT",
        to_text(st.session_state.history),
        file_name="conversation.txt",
        use_container_width=True,
    )
