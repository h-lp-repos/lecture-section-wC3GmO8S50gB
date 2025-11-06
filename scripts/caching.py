"""
Caching: Reusing responses and diagnostics.
"""

cache = {}

def get_answer(query, create_prompt, llm_generate):
    if query in cache:
        return cache[query]
    else:
        prompt = create_prompt(query)
        answer = llm_generate(prompt)
        cache[query] = answer
        return answer


# Example usage with dummy llm_generate
if __name__ == '__main__':
    dummy_llm = lambda prompt: "This is a dummy answer."
    answer = get_answer("Test query", lambda q: f"Prompt for {q}", dummy_llm)
    print(answer)
