import sys
from pathlib import Path

import streamlit as st


ROOT = Path(__file__).resolve().parent.parent
sys.path.append(str(ROOT))

from src.chat_service import ChatService

st.set_page_config(
    page_title="AI Document Assistant",
    page_icon="🤖",
)

st.title("🤖 AI Document Assistant")

chat_service = ChatService()
if "messages" not in st.session_state:
    st.session_state["messages"] = []

for message in st.session_state["messages"]:

    with st.chat_message(message["role"]):

        st.markdown(message["content"])
        
        
        
        
question = st.chat_input("Pose une question")

if question:

    # Ajouter le message utilisateur
    st.session_state["messages"].append(
        {
            "role": "user",
            "content": question
        }
    )

    # Générer la réponse
    with st.spinner("🤖 Thinking..."):
        answer = chat_service.generate_response(
            st.session_state["messages"]
        )

    # Ajouter la réponse
    st.session_state["messages"].append(
        {
            "role": "assistant",
            "content": answer
        }
    )

    # Relancer Streamlit pour afficher immédiatement les nouveaux messages
    st.rerun()
    