"""
Provenance: Attaching source information to generated answers.
"""

def append_provenance(answer, sources):
    provenance_info = "\n\nSources:\n" + "\n".join(f"- {src}" for src in sources)
    final_answer = answer + provenance_info
    return final_answer


if __name__ == '__main__':
    answer = "This is an example answer."
    sources = ["doc1", "doc2"]
    print(append_provenance(answer, sources))
