from app.rag.retriever import Retriever

retriever = Retriever()

docs = retriever.search(
    "What frontend framework does Spotify use?"
)

print(f"Documents Found: {len(docs)}")
print("\n=========================\n")

for i, doc in enumerate(docs, start=1):
    print(f"Document {i}\n")
    print(doc.page_content[:500])
    print("\n---------------------------\n")