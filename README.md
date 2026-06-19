# PDF-RAG-Assistant

PDF-RAG-Assistant is a Retrieval-Augmented Generation (RAG) application that enables intelligent PDF question answering using semantic search.

Built with **Python, LangChain, OpenAI Embeddings, GPT-5, Qdrant Vector Database, and Docker**.

---

## Tech Stack

* Python
* LangChain
* OpenAI GPT-5
* OpenAI Embeddings (`text-embedding-3-large`)
* Qdrant Vector Database
* Docker
* PyPDFLoader

---

## Setup

### 1. Create a Virtual Environment

```bash
python -m venv .venv
```

### 2. Activate the Environment (Git Bash)

```bash
.venv\Scripts\activate.bat
```

### 3. Install Dependencies

```bash
pip install -r requirements.txt
```

### 4. Save Dependencies

```bash
pip freeze > requirements.txt
```

### 5. Deactivate Environment

```bash
deactivate
```

---

## Environment Variables

Create a `.env` file in the project root and add the following:

```env
OPENAI_API_KEY=your_openai_api_key
QDRANT_URL=http://localhost:6333
```

### Get OpenAI API Key

https://platform.openai.com/api-keys

---

## Running Qdrant with Docker

Make sure Docker Desktop is installed and running.

Start Qdrant:

```bash
docker compose up -d
```

Verify that Qdrant is running:

```text
http://localhost:6333/dashboard
```

Stop Qdrant when finished:

```bash
docker compose down
```

---

## Indexing a PDF

Place your PDF file in the project directory.

By default, the project uses:

```text
nodejs.pdf
```

If you want to use a different PDF, update the filename in `index.py`.

Run the indexing process:

```bash
python index.py
```

This will:

1. Load the PDF
2. Split it into chunks
3. Generate embeddings
4. Store vectors in Qdrant

After completion, you can verify the collection from:

```text
http://localhost:6333/dashboard
```

---

## Chat with the PDF

Run:

```bash
python chat.py
```

The assistant will prompt you to enter questions about the PDF.

Example:

```text
Ask something:
```

Type your question and press Enter.

To exit:

```text
exit
```

---

## Project Workflow

```text
PDF
 ↓
Chunking
 ↓
OpenAI Embeddings
 ↓
Qdrant Vector Database
 ↓
Semantic Retrieval
 ↓
GPT-5
 ↓
Answer with Source Context
```

---

## Project Structure

```text
pdf-rag-assistant/
│
├── chat.py
├── index.py
├── docker-compose.yml
├── requirements.txt
├── .env
├── nodejs.pdf
└── README.md
```

---

## Features

* PDF Question Answering
* Retrieval-Augmented Generation (RAG)
* Semantic Search
* Vector Embeddings with OpenAI
* Qdrant Vector Storage
* Source-Aware Responses
* Dockerized Vector Database

---

## Future Improvements

* Multi-PDF Support
* Hybrid Search (Keyword + Vector)
* Streamlit Web Interface
* Conversation Memory
* Source Citations
* Reranking
* Agentic RAG Workflows

```
```
