
# Ollama Local AI Experiments

A hands-on learning repository documenting my initial exploration of Ollama, local AI models, embeddings, and vector databases using Python.

## About This Repository

This repository contains practical Python experiments performed while learning how to work with locally running AI models through Ollama.

The focus is on understanding how different components work, implementing small code examples, executing them, and observing their outputs.

This is a learning repository, and the implementations are experimental rather than production-ready applications.

## Concepts Explored

### 1. Ollama and Local AI Models
- Introduction to Ollama
- Running AI models locally
- Interacting with Ollama through Python
- Exploring model responses and outputs

### 2. Text Embeddings
- Understanding text embeddings
- Generating vector representations of text
- Experimenting with the Nomic embedding model
- Exploring Sentence Transformers

### 3. Cosine Similarity
- Understanding vector similarity
- Comparing text embeddings
- Practicing similarity calculations

### 4. ChromaDB
- Creating collections
- Storing embeddings
- Working with document data
- Exploring vector storage and retrieval

### 5. FAISS
- Exploring vector indexing
- Understanding similarity search

### 6. LangChain
- Exploring text splitting
- Using RecursiveCharacterTextSplitter
- Understanding document chunking

### 7. Basic RAG Concepts
- Understanding Retrieval-Augmented Generation
- Exploring document retrieval and query workflows

## Technologies and Tools

- Python
- Ollama
- Nomic Embed Text
- Sentence Transformers
- ChromaDB
- FAISS
- LangChain
- NumPy

## Repository Structure

```text
Ollama-Local-AI-Experiments/
│
├── Embedding/
│   ├── cosine_similarity.py
│   ├── nomic_embed_text.py
│   └── test_embeddings_sentence.py
│
├── chromaDB_nomic.py
├── chromaDB_sentence_transformer.py
├── langchain.py
├── rag_query.py
├── data.txt
│
├── requirements.txt
├── .gitignore
└── README.md
```

## Getting Started

### Prerequisites

- Python installed
- Ollama installed and running
- Required Python libraries

### Step 1: Clone the Repository

```bash
git clone https://github.com/Padmasree96/Ollama-Local-AI-Experiments.git
cd Ollama-Local-AI-Experiments
```

### Step 2: Install Dependencies

```bash
pip install -r requirements.txt
```

### Step 3: Pull an Embedding Model

```bash
ollama pull nomic-embed-text
```

### Step 4: Run an Experiment

```bash
python Embedding/nomic_embed_text.py
```

Other Python files can be executed individually depending on the experiment.

Note: Some experiments may require additional models or configuration.

## Learning Objective

The objective is to strengthen my understanding of local AI model usage, vector embeddings, similarity calculations, vector databases, and the fundamentals of RAG through hands-on Python practice.

## Current Status

Learning and experimentation in progress.

More experiments and implementations will be added as I continue exploring the Ollama ecosystem.
