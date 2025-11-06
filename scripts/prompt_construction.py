"""
Prompt construction: Combining context and user question.
"""

def construct_prompt(retrieved_chunks, query):
    prompt = (
        "Use the following context to answer the question.\n\n"
        + "\n---\n".join(retrieved_chunks)
        + f"\n\nQuestion: {query}\nAnswer:"
    )
    return prompt


if __name__ == '__main__':
    from retrieval import retrieve
    from ingestion import ingest
    index, documents = ingest()
    chunks = retrieve("How to manage context budgets?", index, documents)
    prompt = construct_prompt(chunks, "How to manage context budgets?")
    print(prompt)
