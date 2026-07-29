
"""
=========================================================
                    CuraAI - Main Entry Point
=========================================================

This is the entry point of the Streamlit application.

Responsibilities:
1. Configure the Streamlit page.
2. Render the PDF uploader.
3. Render the chatbot interface.
4. Render chat history download section.

NOTE:
This file intentionally contains minimal logic.
All business logic and UI components are delegated
to their respective modules to keep the application
modular and maintainable.
"""

import streamlit as st

# =========================
# Import UI Components
# =========================
from components.upload import render_uploader
from components.history_download import render_history_download
from components.chatUI import render_chat
from styles.theme import load_theme


# ==========================================================
# Streamlit Page Configuration
# This MUST be the first Streamlit command.
# ==========================================================
st.set_page_config(
    page_title="CuraAI • AI Medical Assistant",
    page_icon="🩺",
    layout="wide",
    initial_sidebar_state="expanded"
)
load_theme()


# ==========================================================
# Application Header
# ==========================================================
st.title("🩺 CuraAI")
st.caption(
    "An AI-powered Medical Assistant that answers questions "
    "using your uploaded medical PDFs through Retrieval-Augmented Generation (RAG)."
)

st.divider()


# ==========================================================
# Render Application Sections
# ==========================================================

# PDF Upload Section
render_uploader()

# Main Chat Interface
render_chat()

# Chat History Download
render_history_download()