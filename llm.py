from langchain_ollama import ChatOllama
from config import OLLAMA_BASE_URL, LLM_MODEL

llm = ChatOllama(
    model=LLM_MODEL,
    base_url=OLLAMA_BASE_URL,
    temperature=0,
)