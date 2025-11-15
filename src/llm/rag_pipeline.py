from src.retriever.retriever import Retriever
from src.retriever.vectorstore import VectorStore
from src.llm.llm_client import LLMClient
from src.llm.prompts import build_prompt

class RAGPipeline:
    """
    Full RAG based Text to SQL pipeline
    steps:
    1. Embed question
    2. Retrieve relevant schema chunks
    3. Insert chunks into SQL prompt template
    4. Generate SQL using LLM
    """

    def __init__(self, top_k = 3, model = "qwen3:8b"):
        self.top_k = top_k

        self.vectorstore = VectorStore()
        loaded = self.vectorstore.load()

        if not loaded:
            from src.retriever.chunking import chunk_document

            chunks = chunk_document()

            self.vectorstore.build(chunks)
            self.vectorstore.load()

        self.retriever = Retriever(self.vectorstore)

        self.llm = LLMClient(model = model)

    def run(self, question):
        context_chunks = self.retriever.search(question, top_k = self.top_k)
        system_prompt, user_prompt = build_prompt(context_chunks, question)
        sql = self.llm.complete(system_prompt, user_prompt)
        return {
            "question": question,
            "context_used": context_chunks,
            "sql": sql.strip()
        }

if __name__ == "__main__":
    rag = RAGPipeline(model = "qwen3:8b")
    print(rag.run("show all albums and artists"))


