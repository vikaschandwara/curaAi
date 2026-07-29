# from fastapi import APIRouter, UploadFile, File
# from typing import List
# from modules.load_vectorstore import load_vectorstore
# from fastapi.responses import JSONResponse
# from logger import logger


# router=APIRouter()

# @router.post("/upload_pdfs/")
# async def upload_pdfs(files:List[UploadFile] = File(...)):
#     try:
#         logger.info("Recieved uploaded files")
#         load_vectorstore(files)
#         logger.info("Document added to vectorstore")
#         return {"messages":"Files processed and vectorstore updated"}
#     except Exception as e:
#         logger.exception("Error during PDF upload")
#         return JSONResponse(status_code=500,content={"error":str(e)})

























"""
=========================================================
                PDF Upload API Endpoint
=========================================================

This module exposes the `/upload_pdfs/` endpoint responsible
for processing uploaded PDF documents.

Workflow
--------
1. Receive one or more PDF files.
2. Pass the files to the vector store pipeline.
3. Generate embeddings and store them in Pinecone.
4. Return the upload status to the client.

NOTE:
The actual PDF processing and indexing logic is implemented
inside `modules.load_vectorstore`.
This module only handles the API request and response.
"""

from typing import List

from fastapi import APIRouter, File, UploadFile
from fastapi.responses import JSONResponse

from logger import logger
from modules.load_vectorstore import load_vectorstore

# Router for document upload endpoints.
router = APIRouter()


@router.post("/upload_pdfs/")
async def upload_pdfs(files: List[UploadFile] = File(...)):
    """
    Upload one or more PDF documents and index them into
    the vector database.

    Parameters
    ----------
    files : List[UploadFile]
        List of uploaded PDF documents.

    Returns
    -------
    dict | JSONResponse
        Success message if indexing completes successfully,
        otherwise an error response.
    """

    try:
        logger.info("Received uploaded files.")

        # Process the uploaded documents and add them to the
        # vector database.
        load_vectorstore(files)

        logger.info("Documents successfully added to the vector store.")

        return {
            "messages": "Files processed and vectorstore updated"
        }

    except Exception as exc:
        # Log the complete exception traceback for debugging.
        logger.exception("Error occurred during PDF upload.")

        return JSONResponse(
            status_code=500,
            content={
                "error": str(exc)
            },
        )