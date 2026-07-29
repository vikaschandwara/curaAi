# from fastapi import FastAPI
# from fastapi.middleware.cors import CORSMiddleware
# from middlewares.exception_handlers import catch_exception_middleware
# from routes.upload_pdfs import router as upload_router
# from routes.ask_question import router as ask_router



# app=FastAPI(title="Medical Assistant API",description="API for AI Medical Assistant Chatbot")

# # CORS Setup
# app.add_middleware(
#     CORSMiddleware,
#     allow_origins=["*"],
#     allow_credentials=["*"],
#     allow_methods=["*"],
#     allow_headers=["*"]
# )



# # middleware exception handlers
# app.middleware("http")(catch_exception_middleware)

# # routers

# # 1. upload pdfs documents
# app.include_router(upload_router)
# # 2. asking query
# app.include_router(ask_router)


























"""
=========================================================
                Medical Assistant API
=========================================================

This is the entry point of the FastAPI backend.

Responsibilities
----------------
1. Create the FastAPI application.
2. Configure middleware.
3. Configure CORS.
4. Register API routes.

Available Endpoints
-------------------
POST /upload_pdfs/
    Upload PDF documents and index them into Pinecone.

POST /ask/
    Answer user questions using Retrieval-Augmented
    Generation (RAG).
"""

import os

from dotenv import load_dotenv
from fastapi import FastAPI
from fastapi.middleware.cors import CORSMiddleware

from middlewares.exception_handlers import catch_exception_middleware
from routes.ask_question import router as ask_router
from routes.upload_pdfs import router as upload_router

# ==========================================================
# Environment Configuration
# ==========================================================

load_dotenv()

FRONTEND_URL = os.getenv("FRONTEND_URL", "http://localhost:8501")

# ==========================================================
# FastAPI Application
# ==========================================================

app = FastAPI(
    title="Medical Assistant API",
    description="API for AI Medical Assistant Chatbot",
)

# ==========================================================
# CORS Configuration
# ==========================================================

# Allow requests only from the configured frontend.
app.add_middleware(
    CORSMiddleware,
    allow_origins=[FRONTEND_URL],
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)

# ==========================================================
# Global Middleware
# ==========================================================

# Register the global exception handler so that any
# unhandled exception is converted into a standardized
# JSON response.
app.middleware("http")(catch_exception_middleware)

# ==========================================================
# API Routes
# ==========================================================

# Document upload endpoint.
app.include_router(upload_router)

# Question-answering endpoint.
app.include_router(ask_router)