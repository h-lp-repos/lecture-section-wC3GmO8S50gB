"""
Benchmarking: Evaluating RAG pipeline performance.
"""

import time

def benchmark_queries(queries, func):
    results = []
    for q in queries:
        start = time.time()
        _ = func(q)
        latency = time.time() - start
        results.append((q, latency))
        print(f"Query: {q} - Latency: {latency:.4f}s")
    return results

if __name__ == '__main__':
    # Example dummy function
    dummy_func = lambda q: "ok"
    queries = [
        "What is RAG?",
        "How to manage context budgets?",
        "Explain provenance."
    ]
    benchmark_queries(queries, dummy_func)
