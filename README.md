
---

````md
# 🚀 rag-ai-playground

![GitHub stars](https://img.shields.io/github/stars/SaymbinAziz/rag-ai-playground?style=for-the-badge)
![GitHub forks](https://img.shields.io/github/forks/SaymbinAziz/rag-ai-playground?style=for-the-badge)
![GitHub license](https://img.shields.io/github/license/SaymbinAziz/rag-ai-playground?style=for-the-badge)

![Python](https://img.shields.io/badge/Python-3.10+-blue?style=for-the-badge&logo=python)
![LangChain](https://img.shields.io/badge/LangChain-RAG-green?style=for-the-badge)
![ChromaDB](https://img.shields.io/badge/Chroma-VectorDB-orange?style=for-the-badge)
![Mistral](https://img.shields.io/badge/Mistral-AI-red?style=for-the-badge)
![Streamlit](https://img.shields.io/badge/Streamlit-App-ff4b4b?style=for-the-badge&logo=streamlit)

---

A hands-on **Retrieval-Augmented Generation (RAG)** project built using **LangChain, ChromaDB, Mistral embeddings, and Streamlit**.

> This repository (`rag-ai-playground`) is a complete playground to **learn, build, and experiment with real-world RAG pipelines**.

---

## ✨ Features

- 📄 Chat with any PDF (Streamlit UI)
- 💬 Command-line RAG chatbot
- 🧠 Vector database creation using Chroma
- 🔍 Advanced retrievers (MMR, MultiQuery, Arxiv)
- 🧪 Modular scripts for learning each RAG component

---

## 📁 Project Structure

```text
rag-ai-playground/
│-- app.py                  # Streamlit RAG app
│-- create_database.py      # Build vector DB from PDF
│-- main.py                 # CLI chatbot
│-- requirements.txt
│-- .env
│
├── chroma_db/              # Persistent vector DB (used by app)
│
├── document_loader/        # Learning + experiments
│   ├── chunks.py
│   ├── deeplearning.pdf
│   ├── GRU.pdf
│   ├── notes.txt
│   ├── notes1.txt
│   ├── page.py
│   ├── pdf.py
│   ├── test.py
│   └── text_split.py
│
├── retrievers/             # Retrieval strategy experiments
│   ├── arxiv_test.py
│   ├── mmr_test.py
│   └── multiquery_test.py
│
└── vector_store/           # Vector DB demo
    └── DB.py
````

---

## 🧠 Core Components

### 🔹 `app.py` — Streamlit RAG App

A simple web interface to interact with your PDF.

**What it does:**

* Upload PDF
* Split into chunks (`RecursiveCharacterTextSplitter`)
* Generate embeddings (`MistralAIEmbeddings`)
* Store in Chroma
* Retrieve using **MMR**
* Answer via `ChatMistralAI`

**Run:**

```bash
streamlit run app.py
```

---

### 🔹 `create_database.py` — Vector DB Builder

Creates a persistent Chroma database from a PDF.

**Use when:**

* You want pre-built embeddings
* Required before running CLI chatbot

```bash
python create_database.py
```

---

### 🔹 `main.py` — CLI RAG Chatbot

Terminal-based chatbot using stored embeddings.

**Features:**

* Loads Chroma DB
* Uses MMR retriever
* Infinite chat loop (`0` to exit)

```bash
python main.py
```

---

## 📦 Dependencies

Main tools used:

* LangChain ecosystem
* ChromaDB
* Mistral AI (LLM + embeddings)
* Streamlit
* PyPDF, BeautifulSoup, lxml

Install all:

```bash
pip install -r requirements.txt
```

---

## ⚙️ Environment Setup

Create `.env` file:

```env
MISTRAL_API_KEY=your_api_key_here
```

Optional:

```env
OPENAI_API_KEY=your_openai_api_key_here
```

---

## ▶️ How To Run

### 🟢 Option 1: Web App (Recommended)

```bash
streamlit run app.py
```

**Steps:**

1. Upload PDF
2. Click **Create Vector Database**
3. Ask questions

---

### 🔵 Option 2: CLI Chatbot

```bash
python create_database.py
python main.py
```

---

## ⚠️ Important Note (Path Issue)

There is a naming inconsistency:

| File               | Path Used   |
| ------------------ | ----------- |
| app.py             | `chroma_db` |
| create_database.py | `Chroma-db` |
| main.py            | `chroma-db` |

👉 These are **NOT the same folders**.

**Recommended fix:**

```bash
chroma_db
```

---

## 🧪 Learning Modules

### 📂 `document_loader/`

* PDF loading (`PyPDFLoader`)
* Text loading (`TextLoader`)
* Chunking strategies
* Web page loading

### 📂 `retrievers/`

* MMR vs Similarity
* MultiQuery Retriever
* Arxiv integration

### 📂 `vector_store/`

* Manual document embedding & retrieval

---

## 📌 Project Nature

This is not just a production-ready app — it’s:

> 💡 **A learning-first RAG playground**

You’ll find:

* experimental code
* duplicated logic (learning stages)
* modular test scripts

---

## 🧭 Recommended Learning Path

1. Install dependencies
2. Add API key
3. Run:

```bash
python create_database.py
```

4. Test:

```bash
python main.py
```

5. Launch UI:

```bash
streamlit run app.py
```

6. Explore experiments

---

## 🚀 Future Improvements

* unify vector DB path
* refactor `main.py`
* add FastAPI backend
* deploy online
* improve UI/UX

---

## 👨‍💻 Author

Built as part of a hands-on journey into **AI Engineering and RAG systems**.

---

```

