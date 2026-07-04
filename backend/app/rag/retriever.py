from dotenv import load_dotenv
load_dotenv()

from langchain_openai import OpenAIEmbeddings
from langchain_community.vectorstores import FAISS


class Retriever:

    def __init__(self):

        self.embeddings = OpenAIEmbeddings()

        self.vector_store = FAISS.load_local(
            "data/vector_db",
            self.embeddings,
            allow_dangerous_deserialization=True
        )

    def search(self, question, k=5):

        docs = self.vector_store.similarity_search(
            question,
            k=k
        )

        return docs