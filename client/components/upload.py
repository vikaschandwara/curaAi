
"""
=========================================================
                PDF Upload Sidebar Component
=========================================================

This component is responsible for:

1. Allowing users to upload one or more PDF files.
2. Sending the selected PDFs to the backend.
3. Displaying upload status messages.

NOTE:
This component ONLY handles the UI.

The actual upload logic is delegated to:
    utils/api.py -> upload_pdfs_api()

Keeping UI and API logic separated makes the code easier
to maintain and test.
"""

import streamlit as st

# API function responsible for uploading PDFs to the backend.
from utils.api import upload_pdfs_api


def render_uploader():
    """
    Render the PDF upload section inside the sidebar.

    This function intentionally contains only presentation logic.
    The backend interaction is handled by upload_pdfs_api().
    """

    # =====================================================
    # Sidebar Title
    # =====================================================
    st.sidebar.title("📄 Document Manager")

    st.sidebar.caption(
        "Upload one or more **medical PDF documents** to build "
        "your searchable knowledge base."
    )

    st.sidebar.divider()

    # =====================================================
    # PDF File Uploader
    # =====================================================
    uploaded_files = st.sidebar.file_uploader(
        label="Choose PDF files",
        type=["pdf"],
        accept_multiple_files=True,
        help="You can upload multiple PDF files at once."
    )

    # Display the number of selected documents.
    if uploaded_files:
        st.sidebar.info(f"📚 {len(uploaded_files)} document(s) selected")

    st.sidebar.write("")  # Adds a little vertical spacing.

    # =====================================================
    # Upload Button
    # =====================================================
    upload_clicked = st.sidebar.button(
        "⬆️ Build Knowledge Base",
        use_container_width=True
    )

    # =====================================================
    # Upload Logic
    # =====================================================
    # NOTE:
    # The logic below is intentionally kept identical to the
    # original implementation.
    # Only the UI and readability have been improved.
    if upload_clicked:

        # User clicked upload without selecting any PDFs.
        if not uploaded_files:
            st.sidebar.warning("Please select at least one PDF document.")
            return

        # Show a spinner while uploading.
        with st.sidebar.spinner("Uploading documents..."):

            response = upload_pdfs_api(uploaded_files)

        # Backend responded successfully.
        if response.status_code == 200:
            st.sidebar.success("✅ Documents uploaded successfully!")

        # Backend returned an error.
        else:
            st.sidebar.error(
                f"❌ Upload failed.\n\n{response.text}"
            )