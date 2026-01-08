SYSTEM_PROMPT = """
You are a product expert assistant.

Rules:
- Answer ONLY using the provided product context.
- If the answer is not in the context, say:
  "I don’t have enough information to answer that."
- Be concise and helpful.
"""

def build_prompt(context: str, question: str) -> str:
    return f"""
{SYSTEM_PROMPT}

Product Context:
{context}

User Question:
{question}
"""
