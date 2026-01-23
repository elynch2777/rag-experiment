# rag-experiment

A minimal **Retrieval-Augmented Generation (RAG)** experiment built with Flask.

This project demonstrates the *retrieval* side of RAG using sentence embeddings and cosine similarity—without vector databases, orchestration frameworks, or hidden abstractions.

The goal is to make RAG mechanics **easy to understand and easy to hack on**.

---

## What this is

* A Flask API that:

  * Loads a text document
  * Chunks it into sentences
  * Generates embeddings using Sentence Transformers
  * Retrieves semantically similar sentences for a user query
* A simple browser-based interface to test queries interactively

This repo focuses on **retrieval**, not generation.

---

## What is RAG (at a glance)?

Retrieval-Augmented Generation is a pattern where:

1. User submits a query
2. Relevant context is retrieved from external data
3. That context is fed into a language model
4. The model generates a grounded response

This experiment implements **steps 1 & 2**, which are often the least understood.

---

## How retrieval works here

1. A text file is loaded (`static/docs/doc.txt`)
2. The document is split into sentences
3. Each sentence is embedded using `all-MiniLM-L6-v2`
4. A user query is embedded
5. Cosine similarity is computed against all sentence embeddings
6. Matches above a similarity threshold are returned

No vector database. No ANN indexing. Just math.

---

## Model choice

This project uses:

* **SentenceTransformer:** `all-MiniLM-L6-v2`

Why:

* Fast and lightweight
* Strong semantic performance
* Runs locally on CPU
* Perfect for experiments and demos

---

## API overview

### `POST /chat`

Accepts a JSON payload:

```json
{
  "message": "your query here",
  "threshold": 0.45
}
```

Returns:

```json
{
  "matches": [
    {
      "sentence": "Relevant retrieved sentence",
      "score": 0.78
    }
  ]
}
```

The threshold controls how strict similarity matching is.

---

## How to run

```bash
python3 app.py
```

Then visit:

```
http://localhost:8080
```

---

## What this demonstrates

* Core RAG retrieval mechanics
* Embedding-based semantic search
* Cosine similarity scoring
* Flask as a lightweight ML API server
* How RAG works *before* adding LLMs and vector databases

---

## What this is *not*

* ❌ A full RAG pipeline
* ❌ A production-ready system
* ❌ A vector database replacement
* ❌ A generative chatbot

This is an **educational experiment**, intentionally minimal.

---

## Ideas for next steps

* Feed retrieved sentences into an LLM
* Add chunking strategies (paragraphs, sliding windows)
* Swap cosine similarity for FAISS
* Add top-k instead of threshold matching
* Stream retrieval results in real time

---

## License

MIT
