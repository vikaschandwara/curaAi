# 🩺 CuraAI

<div align="center">

### Intelligent Medical Question Answering using Retrieval-Augmented Generation (RAG)

Transform static medical documents into an AI-powered knowledge assistant using semantic search and Large Language Models.

<br>


![Python](https://img.shields.io/badge/Python-3.12-blue?logo=python)
![FastAPI](https://img.shields.io/badge/FastAPI-Backend-009688?logo=fastapi)
![Streamlit](https://img.shields.io/badge/Streamlit-Frontend-FF4B4B?logo=streamlit)
![LangChain](https://img.shields.io/badge/LangChain-RAG-green)
![Pinecone](https://img.shields.io/badge/Pinecone-Vector_DB-blueviolet)
![Gemini](https://img.shields.io/badge/Google-Gemini-orange)
![Groq](https://img.shields.io/badge/Groq-Llama_3.1-black)
![Docker](https://img.shields.io/badge/Docker-Containerized-2496ED?logo=docker)
![AWS](https://img.shields.io/badge/AWS-EC2-232F3E?logo=amazonaws)
![License](https://img.shields.io/badge/License-MIT-green)

</div>

---

# 🎥 Project Demo

<div align="center">

<a href="https://youtu.be/g9zQv6vnxws" target="_blank">
    <img src="https://img.youtube.com/vi/g9zQv6vnxws/maxresdefault.jpg"
         alt="CuraAI Demo"
         width="900">
</a>

### ▶️ Click the preview above to watch the complete project walkthrough

</div>

---

# 📖 Overview

CuraAI is an end-to-end **Retrieval-Augmented Generation (RAG)** application that allows users to upload medical PDF documents and ask questions using natural language.

Instead of relying solely on a Large Language Model's internal knowledge, CuraAI retrieves the most relevant document chunks through semantic search before generating responses. This retrieval-first approach improves factual accuracy, reduces hallucinations, and grounds every answer in the uploaded medical documents.

The project demonstrates how modern AI systems combine LLMs, vector databases, embeddings, REST APIs, and cloud deployment to build production-ready domain-specific assistants.

---

# ✨ Features

- 📄 Upload one or multiple PDF documents
- 🧩 Automatic document parsing and chunking
- 🧠 Semantic embeddings using Google Gemini
- 🗂️ Vector storage with Pinecone
- 🔎 Semantic similarity search
- 🤖 AI-generated answers using Groq Llama 3.1
- ⚡ FastAPI REST backend
- 💬 Interactive Streamlit frontend
- 🔒 Environment variable based configuration
- 🐳 Fully Dockerized application
- ☁️ Production deployment on AWS EC2
- 🌐 Nginx reverse proxy configuration
- 📚 Modular and scalable project architecture

---

# 🏗️ System Architecture

```
                      User
                        │
                        ▼
              Streamlit Frontend
                        │
                 HTTP REST API
                        │
                        ▼
                 FastAPI Backend
                        │
        ┌───────────────┴───────────────┐
        │                               │
        ▼                               ▼
Upload Medical PDFs             User Question
        │                               │
        ▼                               ▼
 PDF Processing           Generate Query Embedding
        │                               │
        ▼                               ▼
 Text Chunking           Google Gemini Embeddings
        │                               │
        └───────────────┬───────────────┘
                        ▼
              Pinecone Vector Database
                        │
                        ▼
              Semantic Similarity Search
                        │
                        ▼
             Relevant Document Chunks
                        │
                        ▼
          LangChain Retrieval Pipeline
                        │
                        ▼
               Groq Llama 3.1 Instant
                        │
                        ▼
                AI Generated Response
```

---

# 🔄 Request Flow

```
User Uploads PDF
        │
        ▼
Extract Text (PyPDF)
        │
        ▼
Split into Chunks
        │
        ▼
Generate Embeddings
        │
        ▼
Store in Pinecone
        │
        ▼
User Asks Question
        │
        ▼
Generate Query Embedding
        │
        ▼
Retrieve Top Relevant Chunks
        │
        ▼
Build Context
        │
        ▼
Groq Llama 3.1
        │
        ▼
Generate Response
        │
        ▼
Return Answer
```

---

# 🚀 Technology Stack

| Category | Technology |
|-----------|------------|
| Programming Language | Python |
| Frontend | Streamlit |
| Backend | FastAPI |
| AI Framework | LangChain |
| Embedding Model | Google Gemini Embeddings |
| Vector Database | Pinecone |
| Large Language Model | Groq Llama 3.1 Instant |
| PDF Processing | PyPDF |
| Deployment | Docker |
| Reverse Proxy | Nginx |
| Cloud Platform | AWS EC2 |
| Version Control | Git & GitHub |

---

# 📂 Project Structure

```
CuraAI
│
├── client
│   ├── components
│   ├── styles
│   ├── utils
│   ├── app.py
│   ├── config.py
│   └── Dockerfile
│
├── server
│   ├── middlewares
│   ├── modules
│   ├── routes
│   ├── logger.py
│   ├── main.py
│   └── Dockerfile
│
├── assets
│
├── docker-compose.yml
│
├── README.md
│
└── Documentation
    ├── API.md
    ├── Backend.md
    ├── Frontend.md
    ├── Docker.md
    ├── AWS.md
    ├── Security.md
    ├── RAG Pipeline.md
    ├── System Architecture.md
    └── Interview Guide.md
```

---

# ⚙️ Environment Variables

Create a `.env` file inside the **server** directory.

```env
GOOGLE_API_KEY=

GROQ_API_KEY=

PINECONE_API_KEY=

PINECONE_INDEX_NAME=

PINECONE_ENVIRONMENT=
```

---

# 🚀 Running Locally

## Clone Repository

```bash
git clone https://github.com/<your-username>/CuraAI.git

cd CuraAI
```

---

## Backend

```bash
cd server

python -m venv venv

# Linux / macOS
source venv/bin/activate

# Windows
venv\Scripts\activate

pip install -r requirements.txt

uvicorn main:app --reload
```

---

## Frontend

```bash
cd client

python -m venv venv

# Linux / macOS
source venv/bin/activate

# Windows
venv\Scripts\activate

pip install -r requirements.txt

streamlit run app.py
```

---

# 🐳 Docker Deployment

Build and start both services using Docker Compose.

```bash
docker compose up --build
```

This launches:

| Service | Port |
|----------|------|
| FastAPI Backend | 8000 |
| Streamlit Frontend | 8501 |

To stop the containers:

```bash
docker compose down
```

---

# ☁️ AWS Deployment

The application is deployed on an AWS EC2 instance using Docker containers.

Deployment includes:

- Dockerized FastAPI backend
- Dockerized Streamlit frontend
- Docker Compose orchestration
- Nginx Reverse Proxy
- Public HTTP access
- Environment variable configuration
- Persistent cloud deployment

---

# 🌐 REST API

## Upload PDF

```
POST /upload_pdfs/
```

Uploads one or more PDF documents and stores their embeddings in Pinecone.

---

## Ask Question

```
POST /ask/
```

Accepts a natural language query and returns an AI-generated response grounded in the uploaded documents.

---

# 🧠 Why Retrieval-Augmented Generation?

Traditional LLMs rely only on pre-trained knowledge and may produce hallucinated or outdated responses.

Retrieval-Augmented Generation (RAG) improves this process by retrieving the most relevant information from external documents before generating an answer.

Benefits include:

- Higher factual accuracy
- Reduced hallucinations
- Context-aware responses
- No model fine-tuning required
- Supports dynamic document uploads

---

# 📸 Screenshots

> Screenshots will be added soon.

Suggested screenshots:

- Home Page
- PDF Upload
- Chat Interface
- Generated Response
- AWS Deployment

---

# 🎯 Learning Outcomes

This project helped me gain practical experience with:

- Retrieval-Augmented Generation (RAG)
- Semantic Search
- Vector Databases
- LangChain Pipelines
- Prompt Engineering
- REST API Design
- FastAPI
- Streamlit
- Docker
- Docker Compose
- AWS EC2 Deployment
- Nginx Reverse Proxy
- Production-ready Backend Development

---

# 🛣️ Future Improvements

- User Authentication
- Conversation History
- Streaming Responses
- Source Citation
- Multi-user Support
- Redis Caching
- Background Workers
- Monitoring Dashboard
- CI/CD Pipeline
- Hybrid Search
- OCR Support
- Medical Knowledge Base Expansion

---

# 📚 Documentation

| Document | Description |
|----------|-------------|
| System Architecture | Overall project architecture |
| Backend | Backend implementation |
| Frontend | Frontend implementation |
| API | REST API documentation |
| RAG Pipeline | Retrieval pipeline explanation |
| Docker | Dockerization guide |
| AWS | AWS deployment guide |
| Security | Security considerations |
| Interview Guide | Common interview questions |

---

# 🤝 Contributing

Contributions, suggestions, and improvements are welcome.

If you would like to contribute:

1. Fork the repository
2. Create a feature branch

```bash
git checkout -b feature/new-feature
```

3. Commit your changes

```bash
git commit -m "Add new feature"
```

4. Push to GitHub

```bash
git push origin feature/new-feature
```

5. Open a Pull Request

---

# 📄 License

This project is licensed under the MIT License.

See the LICENSE file for more information.

---

# 👨‍💻 Author

**Vikas Chandwara**

B.Tech, Electrical Engineering  
Malaviya National Institute of Technology (MNIT), Jaipur

Interested in Backend Engineering, Artificial Intelligence, Distributed Systems, and System Design.

---

# ⭐ Support

If you found this project helpful or learned something from it, consider giving it a ⭐ on GitHub.

Your support helps the project reach more developers and motivates future open-source work.
