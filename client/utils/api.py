
"""
=========================================================
                CuraAI - API Client
=========================================================

This module acts as the communication layer between the
Streamlit frontend and the FastAPI backend.

Responsibilities
----------------
1. Upload PDF documents.
2. Send user questions.
3. Return backend responses.

Why keep API calls here?
------------------------
Keeping all HTTP requests in one place makes the project
easier to maintain. If the backend URL changes or new
endpoints are added, only this file needs to be updated.
"""

import requests

from config import API_URL

# ==========================================================
# Configuration
# ==========================================================

# Timeout (in seconds) for PDF uploads.
# Uploading and indexing large PDFs can take longer.
UPLOAD_TIMEOUT = 300

# Timeout (in seconds) for question answering.
QUERY_TIMEOUT = 120

# Reuse a single HTTP session for better performance.
session = requests.Session()


def upload_pdfs_api(files):
    """
    Upload one or more PDF documents to the backend.

    Parameters
    ----------
    files : list
        List of uploaded PDF files received from Streamlit.

    Returns
    -------
    requests.Response
        Backend response object.

    Raises
    ------
    Exception
        If the request cannot be completed.
    """

    # Convert Streamlit UploadedFile objects into the
    # multipart/form-data format expected by FastAPI.
    files_payload = [
        (
            "files",
            (
                file.name,
                file.read(),
                "application/pdf"
            )
        )
        for file in files
    ]

    try:
        response = session.post(
            url=f"{API_URL}/upload_pdfs/",
            files=files_payload,
            timeout=UPLOAD_TIMEOUT
        )

        return response

    except requests.exceptions.RequestException as e:
        raise Exception(
            f"Failed to upload PDF documents.\nReason: {e}"
        ) from e


def ask_question(question: str):
    """
    Send a user question to the backend.

    Parameters
    ----------
    question : str
        User's medical question.

    Returns
    -------
    requests.Response
        Backend response containing the generated answer.

    Raises
    ------
    Exception
        If the backend cannot be reached.
    """

    try:
        response = session.post(
            url=f"{API_URL}/ask/",
            data={"question": question},
            timeout=QUERY_TIMEOUT
        )

        return response

    except requests.exceptions.RequestException as e:
        raise Exception(
            f"Failed to connect to the backend server.\nReason: {e}"
        ) from e