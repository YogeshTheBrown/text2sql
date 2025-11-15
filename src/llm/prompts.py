SQL_SYSTEM_PROMPT = """
You are an expert Text-to-SQL generator.
You MUST return only valid SQL for SQLite databases.
You should:
- Use correct table and column names
- Use retrieved schema context
- Avoid hallucinating tables or columns
- Do NOT explain the SQL unless asked
"""

SQL_USER_PROMPT = """
You are given relevant database schema context below:

---------------------
{context}
---------------------

Convert the following natural language question into a valid SQL query:

"{question}"

Return ONLY SQL. No explanation.
"""

def build_prompt(context_chunks, question):
    context_text = "\n\n".join(context_chunks)
    return SQL_SYSTEM_PROMPT, SQL_USER_PROMPT.format(
        context=context_text,
        question=question
    )