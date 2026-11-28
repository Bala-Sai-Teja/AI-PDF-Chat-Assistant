# AI PDF Chat Assistant 🤖📄

An AI-powered document question-answering application built using **Retrieval Augmented Generation (RAG)**. The application allows users to upload PDF documents and ask questions based on the document content. It retrieves relevant information from the uploaded document and uses a Large Language Model (LLM) to generate accurate, context-aware responses.

---

## 🚀 Features

- Upload PDF documents through an interactive web interface
- Extract text from PDF files
- Split documents into meaningful chunks
- Generate semantic embeddings using Google's embedding model
- Store document vectors in ChromaDB vector database
- Retrieve relevant document sections using similarity search
- Generate AI responses using Gemini LLM with retrieved context
- Simple and interactive Streamlit user interface

---

## 🏗️ Architecture

```
                 User
                  |
                  |
          Upload PDF / Ask Question
                  |
                  ↓
        Streamlit Application
                  |
        ┌─────────┴─────────┐
        |                   |
        ↓                   ↓
 PDF Processing        User Question
        |                   |
        ↓                   ↓
 Text Extraction     Question Embedding
        |
        ↓
 Text Chunking
        |
        ↓
 Document Embeddings
        |
        ↓
      ChromaDB
   Vector Database
        |
        ↓
 Similarity Search
        |
        ↓
 Relevant Document Context
        |
        ↓
 Gemini LLM
        |
        ↓
 Generated Answer
```

---

## 🧠 How RAG Works

Traditional LLM applications rely only on the model's existing knowledge.

This project uses **Retrieval Augmented Generation (RAG)**:

1. The uploaded PDF is converted into text.
2. The text is divided into smaller chunks.
3. Each chunk is converted into a numerical vector (embedding).
4. Embeddings are stored in a vector database.
5. When a user asks a question:
   - The question is converted into an embedding.
   - Similar document chunks are retrieved.
   - Retrieved information is provided as context to Gemini.
   - Gemini generates a response based on the document.

---

## 🛠️ Tech Stack

### Programming Language
- Python

### Frontend
- Streamlit

### AI / LLM
- Google Gemini API
- Google Gemini Embedding Model

### Vector Database
- ChromaDB

### Document Processing
- PyPDF

### Environment Management
- Python Virtual Environment
- python-dotenv

---

## 📂 Project Structure

```
AI-PDF-Chat-Assistant
│
├── app.py                    # Streamlit application
│
├── services
│   ├── gemini.py             # Gemini LLM integration
│   ├── embeddings.py         # Text embedding generation
│   ├── pdf_reader.py         # PDF text extraction
│   ├── text_splitter.py      # Document chunking
│   ├── vector_store.py       # ChromaDB operations
│   └── ingestion.py          # PDF ingestion pipeline
│
├── requirements.txt          # Python dependencies
├── .env                      # API keys (not committed)
└── README.md
```

---

## ⚙️ Installation & Setup

### 1. Clone the repository

```bash
git clone <repository-url>

cd AI-PDF-Chat-Assistant
```

---

### 2. Create virtual environment

```bash
python -m venv .venv
```

Activate:

Windows PowerShell:

```powershell
.venv\Scripts\Activate
```

---

### 3. Install dependencies

```bash
pip install -r requirements.txt
```

---

### 4. Configure API Key

Create a `.env` file in the project root:

```
GOOGLE_API_KEY=your_api_key_here
```

---

### 5. Run Application

```bash
streamlit run app.py
```

Open the displayed localhost URL in your browser.

---

## 📌 Future Enhancements

- Support multiple PDF uploads
- Add chat history using Streamlit session state
- Improve chunking strategy using token-based splitting
- Add document metadata filtering
- Add persistent ChromaDB storage
- Add authentication
- Deploy using Azure / Cloud platform

---

## 🎯 Learning Outcomes

Through this project, I implemented:

- LLM integration using Gemini API
- Retrieval Augmented Generation (RAG)
- Vector embeddings
- Semantic search
- Vector database operations
- Document processing pipelines
- AI application architecture design

---

## 👨‍💻 Author

**Bala Sai Teja Shariyala**

AI Engineer | Python Developer# AI-PDF-Chat-Assistant
