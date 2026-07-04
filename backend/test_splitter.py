from app.rag.pdf_loader import PDFLoader
from app.rag.text_splitter import DocumentSplitter

loader = PDFLoader("data/pdf/sample.pdf")
documents = loader.load()

splitter = DocumentSplitter()
chunks = splitter.split(documents)

print(f"Pages Loaded : {len(documents)}")
print(f"Chunks Created : {len(chunks)}")

print("\nFirst Chunk:\n")
print(chunks[0].page_content)