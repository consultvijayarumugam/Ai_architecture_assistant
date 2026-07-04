from dotenv import load_dotenv

load_dotenv()

from langchain_openai import ChatOpenAI
from app.rag.retriever import Retriever


class ChatService:

    def __init__(self):

        self.llm = ChatOpenAI(
            model="gpt-4.1-mini",
            temperature=0
        )

        self.retriever = Retriever()

    def chat(self, question):

        docs = self.retriever.search(question)

        context = "\n\n".join(
            [doc.page_content for doc in docs]
        )

        prompt = f"""
You are an AI Assistant.

Answer ONLY from the given context.

Context:

{context}

Question:

{question}
"""

        response = self.llm.invoke(prompt)

        return response.content