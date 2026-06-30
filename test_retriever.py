from retriever import retriever

query = "What is ChaiCode?"

docs = retriever.invoke(query)

print(f"Found {len(docs)} documents")

for i, doc in enumerate(docs, start=1):
    print("=" * 80)
    print(f"Document {i}")
    print(doc.metadata)
    print()
    print(doc.page_content[:500])