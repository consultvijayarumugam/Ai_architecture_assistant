from app.rag.pdf_loader import PDFLoader
from app.rag.text_splitter import DocumentSplitter
from app.rag.vector_store import VectorStore
from app.rag.entity_extractor import EntityExtractor
from app.database.graph_store import GraphStore

import os

PDF_FOLDER = "data/pdf"


def ingest():

    splitter = DocumentSplitter()
    vector_store = VectorStore()
    extractor = EntityExtractor()
    graph = GraphStore()

    all_chunks = []

    for file in os.listdir(PDF_FOLDER):

        if not file.endswith(".pdf"):
            continue

        print(f"\nProcessing: {file}")

        pdf_path = os.path.join(PDF_FOLDER, file)

        loader = PDFLoader(pdf_path)

        documents = loader.load()

        chunks = splitter.split(documents)

        print(f"Chunks : {len(chunks)}")

        all_chunks.extend(chunks)

        # Build Knowledge Graph
        for chunk in chunks:

            try:

                graph_data = extractor.extract(chunk.page_content)

                graph.save_graph(graph_data)

            except Exception as e:

                print("Extraction Error:", e)

    print("\nCreating FAISS Index...")

    vector_store.create(all_chunks)

    graph.close()

    print("\nKnowledge Base Created Successfully 🚀")


if __name__ == "__main__":
    ingest()