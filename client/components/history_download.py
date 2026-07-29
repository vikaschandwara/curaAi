
"""
=========================================================
            CuraAI - Chat History Downloader
=========================================================

This component allows users to download the complete
conversation as a plain text (.txt) file.

Responsibilities:
1. Check whether a conversation exists.
2. Convert the chat history into readable text.
3. Provide a download button.

NOTE:
This component only handles presentation.
No chat logic or backend interaction happens here.
"""

import streamlit as st


def render_history_download():
    """
    Render the download button for the current chat history.

    The button is displayed only if at least one chat
    message exists in the current session.
    """

    # =====================================================
    # Ensure chat history exists
    # =====================================================
    # NOTE:
    # The application stores conversations inside:
    # st.session_state.messages
    #
    # The previous implementation checked for "message",
    # which appears to be a typo and prevented the
    # download button from showing correctly.
    if not st.session_state.get("messages"):
        return

    st.divider()

    st.subheader("📥 Export Conversation")

    st.caption(
        "Download the current conversation as a plain text file."
    )

    # =====================================================
    # Convert chat messages into readable text
    # =====================================================
    chat_text = "\n\n".join(
        [
            f"{message['role'].upper()}:\n{message['content']}"
            for message in st.session_state.messages
        ]
    )

    # =====================================================
    # Download Button
    # =====================================================
    st.download_button(
        label="⬇️ Download Chat History",
        data=chat_text,
        file_name="curaai_chat_history.txt",
        mime="text/plain",
        use_container_width=True,
        help="Save the current conversation for future reference."
    )