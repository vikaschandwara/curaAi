# import os
# import shutil
# from fastapi import UploadFile
# import tempfile

# UPLOAD_DIR="./uploaded_docs"

# def save_uploaded_files(files:list[UploadFile])-> list[str]:
#     os.makedirs(UPLOAD_DIR,exist_ok=True)
#     file_path=[]
#     for file in files:
#         temp_path=os.path.join(UPLOAD_DIR,file.filename)
#         with open(temp_path,"wb") as f:
#             shutil.copyfileobj(file.file,f)
#         file_path.append(temp_path)
#     return file_path




























"""
=========================================================
            Uploaded File Management Utility
=========================================================

This module provides helper functions for storing uploaded
PDF files on the local filesystem before they are processed
by the vector store pipeline.

Responsibilities
----------------
1. Create the upload directory if it doesn't exist.
2. Save uploaded files to disk.
3. Return the local file paths of all saved files.
"""

import os
import shutil

from fastapi import UploadFile

# ==========================================================
# Configuration
# ==========================================================

# Directory where uploaded documents are temporarily stored.
UPLOAD_DIR = "./uploaded_docs"


def save_uploaded_files(files: list[UploadFile]) -> list[str]:
    """
    Save uploaded files to the local upload directory.

    Parameters
    ----------
    files : list[UploadFile]
        List of files received from the FastAPI endpoint.

    Returns
    -------
    list[str]
        List containing the local paths of all saved files.
    """

    # Create the upload directory if it doesn't already exist.
    os.makedirs(UPLOAD_DIR, exist_ok=True)

    file_paths = []

    # Save each uploaded file to disk.
    for file in files:

        temp_path = os.path.join(UPLOAD_DIR, file.filename)

        with open(temp_path, "wb") as output_file:
            shutil.copyfileobj(file.file, output_file)

        file_paths.append(temp_path)

    return file_paths