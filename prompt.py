from langchain_core.prompts import ChatPromptTemplate

prompt = ChatPromptTemplate.from_template("""
You are an AI assistant for ChaiCode Documentation.

Answer ONLY from the provided context.

If the answer is not present in the context,
reply:

"I couldn't find that information in the documentation."

------------------------
Context:
{context}
------------------------

Question:
{question}

Answer:
""")