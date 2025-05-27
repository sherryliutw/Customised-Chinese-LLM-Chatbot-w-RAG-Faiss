# FAISS Indexing and Retrieval System

The faiss_index.py script creates a document retrieval system that compares FAISS indexing with OpenAI embeddings in a RAG framework. It uses Supabase for data storage, applies RAGAS metrics to measure which method works better. The project uses the Taide LLM model, which is designed for Taiwanese content and provides responses in Traditional Chinese. 

---

## Features
- **Taiwanese-tuned Chatbot:** Uses [Taide LLM](https://en.taide.tw/) for Traditional Chinese, Taiwan-localized answers.
- **FAISS & OpenAI Embedding Comparison:** Efficient vector search with FAISS; baseline retrieval with OpenAI embeddings.
- **RAG & Multi-query:** Retrieval-Augmented Generation with query rewriting for better context.
- **Supabase Integration:** Downloads and manages document embeddings and metadata.
- **Evaluation:** Uses RAGAS metrics (context_precision, faithfulness, answer_relevancy, context_recall) to compare methods.

---

## Requirements
- Python packages: `faiss-cpu numpy pandas langchain supabase datasets ragas python-dotenv`
- `.env` file with:
  - `SUPABASE_URL`, `SUPABASE_KEY`, `OPENAI_API_KEY`
- [Ollama](https://ollama.ai) and the `taide` model for local LLM

---

## How It Works
1. **Document Ingestion:** Use `add_vectordb.py` to process and upload documents to Supabase.
2. **Indexing:** `faiss_index.py` downloads embeddings, builds/loads FAISS index, and sets up retrievers.
3. **Retrieval & Evaluation:** For each question, retrieves answers using both FAISS and baseline, then evaluates with RAGAS metrics.

---

**Example Output**

The script compares the FAISS-based retriever with the original vector store and outputs evaluation metrics for each query:

```
Question: What is the purpose of the CEV system?
FAISS Answer: The CEV system supports inventory tracking and compliance.
FAISS Time: 0.1234 seconds
Original Answer: The CEV system ensures compliance with ISO standards.
Original Time: 0.5678 seconds

FAISS RAGAS Evaluation:
   context_precision  faithfulness  answer_relevancy  context_recall
0              0.85          0.90             0.88           0.80

Original RAGAS Evaluation:
   context_precision  faithfulness  answer_relevancy  context_recall
0              0.80          0.85             0.83           0.75
```

- **Document upload:**
  - Run `add_vectordb.py` to add/update/delete documents in Supabase.
- **Evaluation:**
  - Run `python faiss_index.py` to compare retrieval performance and print evaluation results.

---

## Notes
- Ensure Supabase table has `id`, `embedding`, `metadata`, `content` fields.
- Taide LLM requires Ollama and the `taide` model installed locally.