<div align="center">

# 🩺 CuraAI

### Intelligent Medical Question Answering using Retrieval-Augmented Generation (RAG)

*Transforming static medical documents into an AI-powered knowledge assistant.*

[![Python](https://img.shields.io/badge/Python-3.11+-3776AB?style=for-the-badge&logo=python&logoColor=white)]()
[![FastAPI](https://img.shields.io/badge/FastAPI-0.115+-009688?style=for-the-badge&logo=fastapi&logoColor=white)]()
[![Streamlit](https://img.shields.io/badge/Streamlit-Frontend-FF4B4B?style=for-the-badge&logo=streamlit&logoColor=white)]()
[![LangChain](https://img.shields.io/badge/LangChain-RAG-1C3C3C?style=for-the-badge)]()
[![Pinecone](https://img.shields.io/badge/Pinecone-Vector_DB-0050FF?style=for-the-badge)]()
[![Gemini](https://img.shields.io/badge/Google-Gemini_Embeddings-4285F4?style=for-the-badge)]()
[![Groq](https://img.shields.io/badge/Groq-Llama_3.1-FF6B00?style=for-the-badge)]()
[![Docker](https://img.shields.io/badge/Docker-Ready-2496ED?style=for-the-badge&logo=docker&logoColor=white)]()
[![AWS](https://img.shields.io/badge/AWS-Deployment-232F3E?style=for-the-badge&logo=amazonaws&logoColor=white)]()
[![License](https://img.shields.io/badge/License-MIT-green?style=for-the-badge)]()

</div>

---

# 📖 Overview

**CuraAI** is a Retrieval-Augmented Generation (**RAG**) powered medical assistant that enables users to upload medical documents and interact with them through natural language conversations.

Instead of relying solely on a Large Language Model's internal knowledge, CuraAI retrieves the most relevant information from user-provided medical documents before generating a response. This significantly improves factual accuracy while reducing hallucinations.

The project demonstrates how modern AI applications combine **LLMs**, **vector databases**, **semantic search**, and **REST APIs** to build intelligent domain-specific assistants.

This project was built to explore real-world AI system design and follows software engineering practices suitable for production-grade applications.

---

# 🎯 Motivation

Large Language Models are powerful but have important limitations:

- They may hallucinate facts.
- They cannot access newly uploaded documents.
- Their responses may not reference domain-specific knowledge.
- They have limited context windows.

Retrieval-Augmented Generation solves these problems by retrieving relevant information before generating an answer.

CuraAI applies this architecture to the **medical domain**, where factual accuracy and contextual grounding are especially important.

---

# ✨ Features

- 📄 Upload one or multiple PDF documents
- 🧩 Automatic document parsing and chunking
- 🧠 Semantic embedding generation using Google Gemini Embeddings
- 🗂️ Vector storage using Pinecone
- 🔎 Semantic similarity search
- 🤖 AI-powered answers using Groq Llama 3.1
- ⚡ FastAPI REST backend
- 💬 Interactive Streamlit chat interface
- 🔒 Environment variable based configuration
- 🐳 Dockerised Architecture
- ☁️ Deployed on AWS
- 📚 Modular project structure following separation of concerns

---

# 🏗️ System Architecture

```
                    User
                      │
                      ▼
          Streamlit Web Interface
                      │
              HTTP REST API
                      │
                      ▼
             FastAPI Backend
                      │
      ┌───────────────┴────────────────┐
      │                                │
      ▼                                ▼
Generate Query Embedding      Upload PDF Documents
      │                                │
      ▼                                ▼
Google Gemini Embeddings      Text Extraction
      │                                │
      ▼                                ▼
 Pinecone Vector Database    Text Chunking
      │                                │
      └───────────────┬────────────────┘
                      ▼
          Semantic Vector Search
                      │
                      ▼
      Relevant Medical Documents
                      │
                      ▼
     LangChain Document Chain
                      │
                      ▼
         Groq Llama 3.1 Instant
                      │
                      ▼
          AI Generated Response
```

A detailed explanation of the architecture can be found in:

```
docs/Architecture.md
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
| Document Loader | PyPDF |
| Deployment | Docker, AWS EC2 |
| Version Control | Git & GitHub |

---

# 📂 Repository Structure

```
CuraAI/

├── assets/
│
├── client/
│   ├── components/
│   ├── utils/
│   ├── app.py
│   └── config.py
│
├── server/
│   ├── modules/
│   ├── routes/
│   ├── uploaded_docs/
│   ├── logger.py
│   └── main.py
│
├── docs/
│   ├── Architecture.md
│   ├── Backend.md
│   ├── Frontend.md
│   ├── RAG-Pipeline.md
│   ├── API.md
│   ├── Docker.md
│   ├── AWS.md
│   ├── Security.md
│   ├── Interview-Notes.md
│   └── Design-Decisions.md
│
├── README.md
├── .gitignore
└── docker-compose.yml
```

A complete explanation of every directory and file is available in:

```
docs/Architecture.md
```

---

# 🚀 Quick Start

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

source venv/bin/activate

# Windows

venv\Scripts\activate

pip install -r requirements.txt

streamlit run app.py
```

---

# 🔑 Environment Variables

Create a `.env` file inside the `server` directory.

```env
GOOGLE_API_KEY=

GROQ_API_KEY=

PINECONE_API_KEY=

PINECONE_INDEX_NAME=

PINECONE_ENVIRONMENT=
```

---

# 🌐 API Endpoints

| Method | Endpoint | Description |
|---------|----------|-------------|
| POST | `/upload_pdfs/` | Upload one or more PDF documents |
| POST | `/ask/` | Ask questions about uploaded documents |

Detailed API documentation:

```
docs/API.md
```

---

# 📸 Screenshots

> Screenshots will be added after deployment.

```
assets/screenshots/
```

---

# 🎥 Demo

A complete walkthrough video will be available after deployment.

```
assets/demo.gif
```

---

# 📚 Documentation

The repository contains detailed technical documentation.

| Document | Description |
|-----------|-------------|
| Architecture.md | Overall system design |
| Backend.md | Backend implementation |
| Frontend.md | Frontend implementation |
| RAG-Pipeline.md | Complete Retrieval-Augmented Generation pipeline |
| API.md | REST API documentation |
| Docker.md | Dockerization guide |
| AWS.md | Deployment on AWS EC2 |
| Security.md | Security considerations |
| Interview-Notes.md | Interview preparation guide |
| Design-Decisions.md | Why specific technologies were chosen |

---

# 🗺️ Roadmap

- [x] PDF Upload
- [x] Semantic Search
- [x] Retrieval-Augmented Generation
- [x] FastAPI Backend
- [x] Streamlit Frontend
- [x] Pinecone Integration
- [x] Gemini Embeddings
- [x] Groq LLM
- [ ] Docker Support
- [ ] Docker Compose
- [ ] AWS EC2 Deployment
- [ ] CI/CD Pipeline
- [ ] Authentication
- [ ] Conversation History
- [ ] Multi-user Support
- [ ] Source Citation
- [ ] Streaming Responses
- [ ] Monitoring & Logging Dashboard

---

# 🤝 Contributing

Contributions, suggestions, and improvements are welcome.

If you'd like to contribute:

1. Fork the repository
2. Create a feature branch
3. Commit your changes
4. Open a Pull Request

---

# 📄 License

This project is licensed under the MIT License.

See the LICENSE file for details.

---

# 👨‍💻 Author

**Vikas Chandwara**

Electrical Engineering Undergraduate  
Malaviya National Institute of Technology Jaipur

Passionate about Software Engineering, Artificial Intelligence, Backend Development, and System Design.

---

# ⭐ Support

If you found this project useful or learned something from it, consider giving it a ⭐ on GitHub.

It helps the project reach more developers and motivates further improvements.

