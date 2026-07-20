# 🤖 AI Multi-Agent Research Assistant

<div align="center">

![Python](https://img.shields.io/badge/Python-3.12-blue?style=for-the-badge&logo=python)
![LangChain](https://img.shields.io/badge/LangChain-Framework-green?style=for-the-badge)
![Mistral AI](https://img.shields.io/badge/Mistral-AI-orange?style=for-the-badge)
![Streamlit](https://img.shields.io/badge/Streamlit-App-red?style=for-the-badge&logo=streamlit)
![ChromaDB](https://img.shields.io/badge/VectorDB-ChromaDB-blueviolet?style=for-the-badge)
![HuggingFace](https://img.shields.io/badge/HuggingFace-Embeddings-yellow?style=for-the-badge)
![License](https://img.shields.io/badge/License-MIT-success?style=for-the-badge)

---

### 🚀 AI Powered Research Assistant built using RAG + LLM + Vector Search

📄 Upload PDFs • 🧠 Generate Embeddings • 🔍 Semantic Search • 🤖 Mistral AI • 📚 Source Attribution

</div>

---

# 🌟 Overview

AI Multi-Agent Research Assistant is an industry-inspired Retrieval-Augmented Generation (RAG) application that allows users to upload research papers, books, lecture notes, and technical documentation, then ask natural language questions and receive context-aware answers backed by the uploaded documents.

Instead of relying solely on an LLM's internal knowledge, the system retrieves the most relevant document chunks using semantic search before generating responses.

This project demonstrates practical implementation of:

- Retrieval-Augmented Generation (RAG)
- Vector Databases
- Large Language Models
- Semantic Search
- Embeddings
- AI Pipelines
- Production-style Backend Architecture

---

# ✨ Features

## 📂 Document Processing

- Upload PDF documents
- Automatic PDF parsing
- Intelligent document chunking
- Metadata extraction
- Automatic vector indexing

---

## 🧠 AI Features

- Retrieval-Augmented Generation (RAG)
- Semantic Search
- Context-aware Question Answering
- Source Attribution
- Multiple relevant chunk retrieval
- Similarity Search

---

## 🤖 LLM

- Mistral AI
- Prompt Engineering
- Structured Prompt Templates
- Context Injection
- Output Parsing

---

## 📚 Embeddings

- HuggingFace Embeddings
- sentence-transformers
- all-mpnet-base-v2

---

## 🗂 Vector Database

- ChromaDB
- Persistent Storage
- Similarity Search
- Automatic Index Management

---

## 💻 User Interface

- Streamlit
- Chat Interface
- PDF Upload
- Progress Tracking
- Processing Status
- Chat History

---

# 🏗 Project Architecture

```
                User
                  │
                  ▼
        Upload PDF Document
                  │
                  ▼
          PDF Loader
                  │
                  ▼
       Document Splitter
                  │
                  ▼
      HuggingFace Embeddings
                  │
                  ▼
             ChromaDB
                  │
                  ▼
         Similarity Search
                  │
                  ▼
            Retrieved Chunks
                  │
                  ▼
          Prompt Template
                  │
                  ▼
            Mistral AI
                  │
                  ▼
         Final AI Response
                  │
                  ▼
        Source Attribution
```

---

# 📁 Project Structure

```
AI-MULTI-AGENT-RESEARCH-ASSISTANT

├── agents/
├── app/
├── data/
├── examples/
├── llm/
├── logs/
├── memory/
├── notebooks/
├── prompts/
├── rag/
│   ├── document_processor.py
│   ├── embeddings.py
│   ├── loaders.py
│   ├── pipeline.py
│   ├── retriever.py
│   ├── splitter.py
│   └── vectordb.py
│
├── reports/
├── services/
├── tests/
├── tools/
├── workflows/
│
├── streamlit_app.py
├── requirements.txt
├── README.md
└── .env
```

---

# ⚙ Tech Stack

| Category | Technology |
|----------|------------|
| Language | Python |
| LLM | Mistral AI |
| Framework | LangChain |
| Vector Database | ChromaDB |
| Embeddings | HuggingFace |
| UI | Streamlit |
| PDF Loader | PyPDF |
| Environment | Python Dotenv |
| Data Validation | Pydantic |
| Vector Search | Similarity Search |

---

# 🧠 Concepts Implemented

✅ Retrieval-Augmented Generation

✅ Semantic Search

✅ Vector Embeddings

✅ Cosine Similarity

✅ Chunking Strategies

✅ Prompt Engineering

✅ Context Injection

✅ Source Attribution

✅ PDF Parsing

✅ Vector Database Management

✅ AI Pipelines

✅ Modular Backend Architecture

---

# 📖 Learning Outcomes

During this project I gained hands-on experience with:

- Designing modular AI applications
- Building production-ready RAG pipelines
- Working with Vector Databases
- Understanding Embeddings
- Prompt Engineering
- Retrieval Strategies
- LangChain Components
- Streamlit Development
- LLM Integration
- Backend Architecture
- AI Application Deployment
- Semantic Search Systems

---

# 🚀 Installation

```bash
git clone https://github.com/yourusername/AI-Multi-Agent-Research-Assistant.git

cd AI-Multi-Agent-Research-Assistant

python -m venv .venv

source .venv/bin/activate

pip install -r requirements.txt
```

---

# 🔑 Environment Variables

Create a `.env`

```env
MISTRAL_API_KEY=your_api_key

VECTOR_DB_PATH=./chroma_db
```

---

# ▶ Run

```bash
streamlit run streamlit_app.py
```

---

# 📷 Screenshots

## 🏠 Home

(Add Screenshot)

---

## 📄 Upload PDF

(Add Screenshot)

---

## 💬 Chat Interface

(Add Screenshot)

---

## 🔍 Source Attribution

(Add Screenshot)

---

# 🚧 Future Improvements

- Multi-Agent Collaboration
- Memory Module
- Multi-PDF Support
- Citation Generation
- Research Report Generation
- Web Search Integration
- Agentic Workflow
- LangGraph Integration
- Conversation Memory
- Cloud Deployment
- Authentication
- REST API

---

# 📈 Project Status

🟢 Active Development

New features are continuously being added.

---

# 🤝 Contributing

Contributions, issues and feature requests are welcome!

Feel free to fork this repository and submit pull requests.

---

# ⭐ Support

If you found this project helpful,

⭐ Star this repository

🍴 Fork it

💡 Share your feedback

---

<div align="center">

## 🚀 Built with ❤️ using Python, LangChain, Mistral AI and ChromaDB

</div>
