# import os
# import time
# from pathlib import Path
# from dotenv import load_dotenv
# from tqdm.auto import tqdm
# from pinecone import Pinecone, ServerlessSpec
# from langchain_community.document_loaders import PyPDFLoader
# from langchain.text_splitter import RecursiveCharacterTextSplitter
# from langchain_google_genai import GoogleGenerativeAIEmbeddings

# load_dotenv()

# GOOGLE_API_KEY=os.getenv("GOOGLE_API_KEY")
# PINECONE_API_KEY=os.getenv("PINECONE_API_KEY")
# PINECONE_ENV="us-east-1"
# PINECONE_INDEX_NAME="medai"

# # print("GOOGLE KEY =", GOOGLE_API_KEY)
# # print("PINECONE_API_KEY =", PINECONE_API_KEY)


# os.environ["GOOGLE_API_KEY"]=GOOGLE_API_KEY

# UPLOAD_DIR="./uploaded_docs"
# os.makedirs(UPLOAD_DIR,exist_ok=True)


# # initialize pinecone instance
# pc=Pinecone(api_key=PINECONE_API_KEY)
# spec=ServerlessSpec(cloud="aws",region=PINECONE_ENV)
# existing_indexes=[i["name"] for i in pc.list_indexes()]


# if PINECONE_INDEX_NAME not in existing_indexes:
#     pc.create_index(
#         name=PINECONE_INDEX_NAME,
#         dimension=3072,
#         metric="dotproduct",
#         spec=spec
#     )
#     while not pc.describe_index(PINECONE_INDEX_NAME).status["ready"]:
#         time.sleep(1)


# index=pc.Index(PINECONE_INDEX_NAME)

# def load_vectorstore(uploaded_files):

#     embed_model = GoogleGenerativeAIEmbeddings(
#         model="models/gemini-embedding-001",
#         google_api_key=GOOGLE_API_KEY
#     )

#     file_paths = []

#     # -----------------------------
#     # Save uploaded PDFs
#     # -----------------------------
#     for file in uploaded_files:

#         save_path = Path(UPLOAD_DIR) / file.filename

#         with open(save_path, "wb") as f:
#             f.write(file.file.read())

#         file_paths.append(str(save_path))

#     # -----------------------------
#     # Process each PDF
#     # -----------------------------
#     for file_path in file_paths:

#         print(f"\n📄 Processing {file_path}")

#         loader = PyPDFLoader(file_path)
#         documents = loader.load()

#         splitter = RecursiveCharacterTextSplitter(
#             chunk_size=500,
#             chunk_overlap=50
#         )

#         chunks = splitter.split_documents(documents)

#         texts = [chunk.page_content for chunk in chunks]

#         print(f"🔍 Embedding {len(texts)} chunks...")

#         embeddings = embed_model.embed_documents(texts)

#         vectors = []

#         for i, (chunk, embedding) in enumerate(zip(chunks, embeddings)):

#             vectors.append(
#                 {
#                     "id": f"{Path(file_path).stem}-{i}",
#                     "values": embedding,
#                     "metadata": {
#                         "text": chunk.page_content,
#                         "page": chunk.metadata.get("page", 0),
#                         "source": chunk.metadata.get("source", file_path),
#                     },
#                 }
#             )

#         print("📤 Uploading to Pinecone...")

#         with tqdm(total=len(vectors), desc="Upserting to Pinecone") as progress:

#             index.upsert(vectors=vectors)

#             progress.update(len(vectors))

#         print(f"✅ Upload complete for {file_path}")
































"""
=========================================================
        PDF Processing & Pinecone Vector Store
=========================================================

This module is responsible for processing uploaded PDF
documents and storing their embeddings in Pinecone.

Responsibilities
----------------
1. Save uploaded PDF files locally.
2. Load PDF contents.
3. Split documents into smaller chunks.
4. Generate embeddings using Gemini.
5. Store vectors in Pinecone.

NOTE:
This module does not perform document retrieval.
It is only responsible for indexing uploaded documents.
"""

import os
import time
from pathlib import Path

from dotenv import load_dotenv
from langchain.text_splitter import RecursiveCharacterTextSplitter
from langchain_community.document_loaders import PyPDFLoader
from langchain_google_genai import GoogleGenerativeAIEmbeddings
from pinecone import Pinecone, ServerlessSpec
from tqdm.auto import tqdm

# ==========================================================
# Environment Configuration
# ==========================================================

load_dotenv()

GOOGLE_API_KEY = os.getenv("GOOGLE_API_KEY")
PINECONE_API_KEY = os.getenv("PINECONE_API_KEY")

PINECONE_ENV = "us-east-1"
PINECONE_INDEX_NAME = "medai"

# Google Generative AI expects the API key as an
# environment variable.
os.environ["GOOGLE_API_KEY"] = GOOGLE_API_KEY

# ==========================================================
# Local Upload Directory
# ==========================================================

UPLOAD_DIR = "./uploaded_docs"

# Create the upload directory if it doesn't already exist.
os.makedirs(UPLOAD_DIR, exist_ok=True)

# ==========================================================
# Pinecone Initialization
# ==========================================================

# Initialize Pinecone client.
pc = Pinecone(api_key=PINECONE_API_KEY)

# Configure the serverless deployment.
spec = ServerlessSpec(
    cloud="aws",
    region=PINECONE_ENV
)

# Retrieve all existing indexes.
existing_indexes = [i["name"] for i in pc.list_indexes()]

# Create the index if it doesn't exist.
if PINECONE_INDEX_NAME not in existing_indexes:

    pc.create_index(
        name=PINECONE_INDEX_NAME,
        dimension=3072,
        metric="dotproduct",
        spec=spec
    )

    # Wait until the index is fully ready.
    while not pc.describe_index(PINECONE_INDEX_NAME).status["ready"]:
        time.sleep(1)

# Connect to the Pinecone index.
index = pc.Index(PINECONE_INDEX_NAME)


def load_vectorstore(uploaded_files):
    """
    Process uploaded PDF files and store their embeddings
    inside Pinecone.

    Parameters
    ----------
    uploaded_files : list
        List of uploaded PDF files received from FastAPI.
    """

    # Initialize the embedding model.
    embed_model = GoogleGenerativeAIEmbeddings(
        model="models/gemini-embedding-001",
        google_api_key=GOOGLE_API_KEY
    )

    file_paths = []

    # ======================================================
    # Save Uploaded PDFs
    # ======================================================

    # Save each uploaded PDF locally so it can be processed
    # by the PDF loader.
    for file in uploaded_files:

        save_path = Path(UPLOAD_DIR) / file.filename

        with open(save_path, "wb") as f:
            f.write(file.file.read())

        file_paths.append(str(save_path))

    # ======================================================
    # Process Each PDF
    # ======================================================

    for file_path in file_paths:

        print(f"\n📄 Processing {file_path}")

        # Load the PDF.
        loader = PyPDFLoader(file_path)
        documents = loader.load()

        # Split the document into overlapping chunks for
        # improved retrieval performance.
        splitter = RecursiveCharacterTextSplitter(
            chunk_size=500,
            chunk_overlap=50
        )

        chunks = splitter.split_documents(documents)

        # Extract plain text from every chunk.
        texts = [chunk.page_content for chunk in chunks]

        print(f"🔍 Embedding {len(texts)} chunks...")

        # Generate embeddings.
        embeddings = embed_model.embed_documents(texts)

        vectors = []

        # Pair every chunk with its corresponding embedding.
        for i, (chunk, embedding) in enumerate(zip(chunks, embeddings)):

            vectors.append(
                {
                    "id": f"{Path(file_path).stem}-{i}",
                    "values": embedding,
                    "metadata": {
                        "text": chunk.page_content,
                        "page": chunk.metadata.get("page", 0),
                        "source": chunk.metadata.get(
                            "source",
                            file_path
                        ),
                    },
                }
            )

        print("📤 Uploading to Pinecone...")

        # Upload all vectors to Pinecone.
        with tqdm(
            total=len(vectors),
            desc="Upserting to Pinecone"
        ) as progress:

            index.upsert(vectors=vectors)

            progress.update(len(vectors))

        print(f"✅ Upload complete for {file_path}")