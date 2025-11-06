"""
Ingestion script: Processing and indexing your knowledge base.
"""

from sentence_transformers import SentenceTransformer
import faiss
import numpy as np
import pandas as pd


def ingest(csv_path='data/sample_documents.csv'):
    df = pd.read_csv(csv_path)
    documents = df['text'].tolist()
    embedder = SentenceTransformer('all-MiniLM-L6-v2')
    embeddings = embedder.encode(documents)
    index = faiss.IndexFlatIP(embeddings.shape[1])
    faiss.normalize_L2(embeddings)
    index.add(embeddings)
    print(f"Indexed {index.ntotal} document chunks.")
    return index, documents


if __name__ == '__main__':
    ingest()
