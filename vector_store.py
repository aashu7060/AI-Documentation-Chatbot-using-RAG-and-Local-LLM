from qdrant_client import QdrantClient
from qdrant_client.models import Distance, VectorParams
from langchain_qdrant import QdrantVectorStore

from embeddings import embeddings
from config import QDRANT_URL, COLLECTION_NAME

client = QdrantClient(url=QDRANT_URL)

print("Connected to Qdrant")

collections = [
    c.name
    for c in client.get_collections().collections
]

print("Existing collections:", collections)

if COLLECTION_NAME not in collections:
    print(f"Creating collection: {COLLECTION_NAME}")

    client.create_collection(
        collection_name=COLLECTION_NAME,
        vectors_config=VectorParams(
            size=768,
            distance=Distance.COSINE,
        ),
    )

    print("Collection created successfully!")

else:
    print("Collection already exists.")

vector_store = QdrantVectorStore(
    client=client,
    collection_name=COLLECTION_NAME,
    embedding=embeddings,
)

print("Vector Store Ready!")