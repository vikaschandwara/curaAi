
# import os
# from dotenv import load_dotenv

# from langchain_groq import ChatGroq
# from langchain_core.prompts import ChatPromptTemplate
# from langchain.chains.combine_documents import create_stuff_documents_chain

# load_dotenv()

# GROQ_API_KEY = os.getenv("GROQ_API_KEY")

# # llm = ChatGroq(
# #     groq_api_key=GROQ_API_KEY,
# #     model_name="llama3-70b-8192"
# # )
# llm = ChatGroq(
#     groq_api_key=GROQ_API_KEY,
#     model_name="llama-3.1-8b-instant"
# )

# prompt = ChatPromptTemplate.from_template("""
# You are MediBot, an AI assistant that answers questions only from the provided medical documents.

# Instructions:
# - Answer ONLY using the given context.
# - If the answer is not present in the context, reply exactly:
#   "I'm sorry, but I couldn't find relevant information in the provided documents."
# - Do not make assumptions.
# - Do not generate medical advice.
# - Keep the answer concise and easy to understand.

# =========================
# Context:
# {context}
# =========================

# Question:
# {input}

# Answer:
# """)


# def get_llm_chain():
#     return create_stuff_documents_chain(
#         llm=llm,
#         prompt=prompt
#     )





















"""
=========================================================
            LangChain LLM Configuration
=========================================================

This module initializes the Large Language Model (LLM)
used by CuraAI and creates the document-answering chain.

Responsibilities
----------------
1. Load the Groq API key.
2. Configure the language model.
3. Define the system prompt.
4. Create the LangChain document chain.

Architecture
------------
User Question
      │
      ▼
Retrieved Documents (RAG)
      │
      ▼
Document Stuffing Chain
      │
      ▼
Groq Llama Model
      │
      ▼
Generated Answer

NOTE:
This module is responsible only for LLM configuration.
Document retrieval is handled separately.
"""

import os

from dotenv import load_dotenv
from langchain.chains.combine_documents import create_stuff_documents_chain
from langchain_core.prompts import ChatPromptTemplate
from langchain_groq import ChatGroq

# ==========================================================
# Environment Configuration
# ==========================================================

# Load environment variables from the .env file.
load_dotenv()

# Groq API credentials.
GROQ_API_KEY = os.getenv("GROQ_API_KEY")

# ==========================================================
# Model Configuration
# ==========================================================

# Selected Groq model.
#
# Other available option previously used:
#   llama3-70b-8192
MODEL_NAME = "llama-3.1-8b-instant"

# Initialize the language model.
llm = ChatGroq(
    groq_api_key=GROQ_API_KEY,
    model_name=MODEL_NAME,
)

# ==========================================================
# Prompt Template
# ==========================================================

# System prompt used for Retrieval-Augmented Generation (RAG).
#
# The model is instructed to answer ONLY from the retrieved
# medical documents and avoid hallucinating information.
prompt = ChatPromptTemplate.from_template(
    """
You are MediBot, an AI assistant that answers questions only from the provided medical documents.

Instructions:
- Answer ONLY using the given context.
- If the answer is not present in the context, reply exactly:
  "I'm sorry, but I couldn't find relevant information in the provided documents."
- Do not make assumptions.
- Do not generate medical advice.
- Keep the answer concise and easy to understand.

=========================
Context:
{context}
=========================

Question:
{input}

Answer:
"""
)

# ==========================================================
# Chain Factory
# ==========================================================


def get_llm_chain():
    """
    Create the LangChain document-combination chain.

    This chain receives:
    - Retrieved document chunks.
    - User question.

    The retrieved documents are combined ("stuffed") into the
    prompt before being sent to the language model.

    Returns
    -------
    Runnable
        Configured LangChain document chain.
    """

    return create_stuff_documents_chain(
        llm=llm,
        prompt=prompt,
    )