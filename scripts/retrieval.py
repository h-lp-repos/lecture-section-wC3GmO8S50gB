"""
Retrieval script: Efficient and context-aware search.
"""

from ingestion import ingest
from sentence_transformers import SentenceTransformer
import faiss


def retrieve(query, index, documents, k=3):
    query_embedding = SentenceTransformer('all-MiniLM-L6-v2').encode([query])
    faiss.normalize_L2(query_embedding)
    D, I = index.search(query_embedding, k)
    retrieved_chunks = [documents[i] for i in I[0]]
    print("Retrieved context chunks:", retrieved_chunks)
    return retrieved_chunks


if __name__ == '__main__':
    index, documents = ingest()
    retrieve("How to manage context budgets?", index, documents)
