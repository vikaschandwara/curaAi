
"""
=========================================================
                CuraAI - Chat Interface
=========================================================

This component is responsible for:

1. Rendering the chat interface.
2. Maintaining chat history using Streamlit Session State.
3. Sending user questions to the backend.
4. Displaying AI responses.

NOTE:
This file intentionally contains NO business logic.

The AI processing pipeline lives entirely inside the backend.
This component only collects user input, displays messages,
and renders responses received from the API.
"""

import streamlit as st

# Backend API function responsible for answering questions.
from utils.api import ask_question


def render_chat():
    """
    Render the main chatbot interface.

    The conversation history is stored in Streamlit's
    session_state so that it persists across reruns.
    """

    # ==========================================================
    # Section Header
    # ==========================================================
    st.subheader("💬 Chat with CuraAI")

    st.caption(
        "Ask questions based on your uploaded medical documents."
    )

    # ==========================================================
    # Initialize Chat History
    # ==========================================================
    if "messages" not in st.session_state:
        st.session_state.messages = []

    # ==========================================================
    # Empty State
    # Display a friendly welcome message before the first question.
    # ==========================================================
    if len(st.session_state.messages) == 0:

        st.info(
            """
### 👋 Welcome to CuraAI

Upload one or more medical PDFs or reports and ask questions about them.

#### Example Questions

- What are the symptoms of diabetes?
- Explain hypertension.
- What medications are mentioned in the report?
- Summarize this document.
- What treatment options are discussed?

Your answers are generated using the uploaded documents through Retrieval-Augmented Generation (RAG).
"""
        )

    # ==========================================================
    # Display Previous Chat Messages
    # ==========================================================
    for message in st.session_state.messages:

        with st.chat_message(message["role"]):
            st.markdown(message["content"])

    # ==========================================================
    # User Input
    # ==========================================================
    user_input = st.chat_input(
        "Ask anything about your uploaded documents..."
    )

    # No question entered.
    if not user_input:
        return

    # ==========================================================
    # Save User Message
    # ==========================================================
    st.session_state.messages.append(
        {
            "role": "user",
            "content": user_input
        }
    )

    # Display user's message immediately.
    with st.chat_message("user"):
        st.markdown(user_input)

    # ==========================================================
    # Assistant Response
    # ==========================================================
    with st.chat_message("assistant"):

        # Show a loading indicator while waiting
        # for the backend to generate an answer.
        with st.spinner("🧠 Searching documents and generating answer..."):

            try:

                # --------------------------------------------------
                # Ask the backend
                # --------------------------------------------------
                response = ask_question(user_input)

                # --------------------------------------------------
                # Successful Response
                # --------------------------------------------------
                if response.status_code == 200:

                    data = response.json()

                    answer = data.get(
                        "answer",
                        "Sorry, I couldn't generate a response."
                    )

                    st.markdown(answer)

                    # Save assistant response.
                    st.session_state.messages.append(
                        {
                            "role": "assistant",
                            "content": answer
                        }
                    )

                # --------------------------------------------------
                # Backend Returned an Error
                # --------------------------------------------------
                else:

                    try:
                        error = response.json().get(
                            "error",
                            response.text
                        )

                    except Exception:
                        error = response.text

                    st.error(f"❌ {error}")

            # ------------------------------------------------------
            # Connection / Network Errors
            # ------------------------------------------------------
            except Exception as e:

                st.error(
                    f"""
Unable to connect to the backend.

Please verify that:

- The FastAPI server is running.
- The backend URL is correct.
- Your internet connection is available.

Error Details:
{e}
"""
                )