from dotenv import load_dotenv
load_dotenv()

from langchain_openai import OpenAIEmbeddings
from langchain_community.vectorstores import FAISS


class VectorStore:

    def __init__(self):
        self.embeddings = OpenAIEmbeddings()

    def create(self, chunks):

        vector_db = FAISS.from_documents(
            chunks,
            self.embeddings
        )

        vector_db.save_local("data/vector_db")

        return vector_db

    def load(self):
        return FAISS.load_local(
            "data/vector_db",
            self.embeddings,
            allow_dangerous_deserialization=True
        )