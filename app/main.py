import streamlit as st

import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
sys.path.append(str(ROOT))

from src.llm import ask_llm

st.set_page_config(
    page_title="AI Document Assistant",
    page_icon="🤖",
)

st.title("🤖 AI Document Assistant")

question = st.text_input("Pose une question :")

if st.button("Envoyer") and question:
    answer = ask_llm(question)

    st.markdown("### Réponse")
    st.write(answer)