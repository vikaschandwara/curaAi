
# from fastapi import APIRouter, Form
# from fastapi.responses import JSONResponse

# from langchain_core.documents import Document
# from langchain_google_genai import GoogleGenerativeAIEmbeddings
# from pinecone import Pinecone

# from modules.llm import get_llm_chain
# from logger import logger

# import os

# router = APIRouter()


# @router.post("/ask/")
# async def ask_question(question: str = Form(...)):
#     try:
#         logger.info(f"User Query: {question}")

#         # ----------------------------
#         # Initialize Pinecone
#         # ----------------------------
#         pc = Pinecone(api_key=os.environ["PINECONE_API_KEY"])
#         index = pc.Index(os.environ["PINECONE_INDEX_NAME"])

#         # ----------------------------
#         # Embed the question
#         # ----------------------------
#         embedding_model = GoogleGenerativeAIEmbeddings(
#             model="models/gemini-embedding-001",
#             google_api_key=os.getenv("GOOGLE_API_KEY"),
#         )

#         query_vector = embedding_model.embed_query(question)

#         # ----------------------------
#         # Search Pinecone
#         # ----------------------------
#         search_result = index.query(
#             vector=query_vector,
#             top_k=3,
#             include_metadata=True,
#         )

#         documents = []

#         for match in search_result.get("matches", []):
#             metadata = match.get("metadata", {})

#             documents.append(
#                 Document(
#                     page_content=metadata.get("text", ""),
#                     metadata=metadata,
#                 )
#             )

#         logger.info(f"Retrieved {len(documents)} documents")

#         print("\n========== Retrieved Documents ==========\n")

#         for i, doc in enumerate(documents, 1):
#             print(f"Document {i}")
#             print("-" * 50)
#             print(doc.page_content[:1000])
#             print()

#         print("=========================================\n")

#         if not documents:
#             return JSONResponse(
#                 status_code=404,
#                 content={
#                     "answer": "No relevant information was found in the uploaded documents."
#                 },
#             )

#         # ----------------------------
#         # Generate Answer
#         # ----------------------------
#         chain = get_llm_chain()

#         answer = chain.invoke(
#             {
#                 "input": question,
#                 "context": documents,
#             }
#         )

#         logger.info("Query Successful")
#         logger.info(f"LLM Output Type: {type(answer)}")

#         # If the chain returns a string
#         if isinstance(answer, str):
#             return JSONResponse(
#                 status_code=200,
#                 content={"answer": answer},
#             )

#         # If the chain returns a dictionary
#         if isinstance(answer, dict):

#             if "answer" in answer:
#                 return JSONResponse(
#                     status_code=200,
#                     content={"answer": answer["answer"]},
#                 )

#             if "output_text" in answer:
#                 return JSONResponse(
#                     status_code=200,
#                     content={"answer": answer["output_text"]},
#                 )

#             return JSONResponse(
#                 status_code=200,
#                 content=answer,
#             )

#         # Fallback
#         return JSONResponse(
#             status_code=200,
#             content={"answer": str(answer)},
#         )

#     except Exception as e:
#         logger.exception("Error processing question")

#         return JSONResponse(
#             status_code=500,
#             content={"error": str(e)},
#         )



























"""
=========================================================
                Question Answering API
=========================================================

This module exposes the `/ask/` endpoint responsible for
answering user questions using Retrieval-Augmented
Generation (RAG).

Workflow
--------
1. Receive the user's question.
2. Generate an embedding for the question.
3. Search Pinecone for relevant document chunks.
4. Convert retrieved chunks into LangChain Documents.
5. Invoke the LLM with the retrieved context.
6. Return the generated answer.

NOTE:
This module only orchestrates the RAG pipeline.
Document indexing is handled separately during PDF upload.
"""

import os

from fastapi import APIRouter, Form
from fastapi.responses import JSONResponse
from langchain_core.documents import Document
from langchain_google_genai import GoogleGenerativeAIEmbeddings
from pinecone import Pinecone

from logger import logger
from modules.llm import get_llm_chain

router = APIRouter()


@router.post("/ask/")
async def ask_question(question: str = Form(...)):
    """
    Answer a user question using the uploaded medical
    documents as context.

    Parameters
    ----------
    question : str
        User's query submitted through the frontend.

    Returns
    -------
    JSONResponse
        Generated answer or an appropriate error response.
    """

    try:
        logger.info(f"User Query: {question}")

        # ==================================================
        # Initialize Pinecone
        # ==================================================

        # Connect to the existing Pinecone index.
        pc = Pinecone(api_key=os.environ["PINECONE_API_KEY"])
        index = pc.Index(os.environ["PINECONE_INDEX_NAME"])

        # ==================================================
        # Generate Query Embedding
        # ==================================================

        # Convert the user's question into a dense vector
        # representation using Gemini embeddings.
        embedding_model = GoogleGenerativeAIEmbeddings(
            model="models/gemini-embedding-001",
            google_api_key=os.getenv("GOOGLE_API_KEY"),
        )

        query_vector = embedding_model.embed_query(question)

        # ==================================================
        # Retrieve Relevant Documents
        # ==================================================

        # Perform similarity search in Pinecone.
        search_result = index.query(
            vector=query_vector,
            top_k=3,
            include_metadata=True,
        )

        documents = []

        # Convert Pinecone search results into LangChain
        # Document objects expected by the document chain.
        for match in search_result.get("matches", []):

            metadata = match.get("metadata", {})

            documents.append(
                Document(
                    page_content=metadata.get("text", ""),
                    metadata=metadata,
                )
            )

        logger.info(f"Retrieved {len(documents)} document(s).")

        # ==================================================
        # Debug Output
        # ==================================================

        print("\n========== Retrieved Documents ==========\n")

        for i, doc in enumerate(documents, start=1):

            print(f"Document {i}")
            print("-" * 50)
            print(doc.page_content[:1000])
            print()

        print("=========================================\n")

        # ==================================================
        # No Matching Documents
        # ==================================================

        if not documents:

            return JSONResponse(
                status_code=404,
                content={
                    "answer": (
                        "No relevant information was found "
                        "in the uploaded documents."
                    )
                },
            )

        # ==================================================
        # Generate Answer
        # ==================================================

        chain = get_llm_chain()

        answer = chain.invoke(
            {
                "input": question,
                "context": documents,
            }
        )

        logger.info("Query processed successfully.")
        logger.info(f"LLM Output Type: {type(answer)}")

        # ==================================================
        # Response Formatting
        # ==================================================

        # LangChain chains may return different response
        # formats depending on the chain configuration.

        if isinstance(answer, str):

            return JSONResponse(
                status_code=200,
                content={
                    "answer": answer
                },
            )

        if isinstance(answer, dict):

            if "answer" in answer:

                return JSONResponse(
                    status_code=200,
                    content={
                        "answer": answer["answer"]
                    },
                )

            if "output_text" in answer:

                return JSONResponse(
                    status_code=200,
                    content={
                        "answer": answer["output_text"]
                    },
                )

            return JSONResponse(
                status_code=200,
                content=answer,
            )

        # Fallback for any other response type.
        return JSONResponse(
            status_code=200,
            content={
                "answer": str(answer)
            },
        )

    except Exception as exc:

        # Log the complete exception traceback.
        logger.exception("Error processing user question.")

        return JSONResponse(
            status_code=500,
            content={
                "error": str(exc)
            },
        )