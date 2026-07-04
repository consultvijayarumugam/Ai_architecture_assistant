from app.rag.pdf_loader import PDFLoader
from app.rag.text_splitter import DocumentSplitter
from app.rag.vector_store import VectorStore

loader = PDFLoader("data/pdf/sample.pdf")
documents = loader.load()

splitter = DocumentSplitter()
chunks = splitter.split(documents)

vector = VectorStore()
db = vector.create(chunks)

print("Vector DB Created Successfully 🚀")
print(f"Chunks Indexed: {len(chunks)}")