from app.rag.pdf_loader import PDFLoader

loader = PDFLoader("data/pdf/sample.pdf")

documents = loader.load()

print(f"Pages Loaded: {len(documents)}")

print(documents[0].page_content[:500])