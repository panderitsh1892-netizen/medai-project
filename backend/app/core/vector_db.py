from qdrant_client import AsyncQdrantClient
from qdrant_client.http import models
from app.core.config import settings

# Initialize asynchronous Qdrant client
qdrant_client = AsyncQdrantClient(host=settings.QDRANT_HOST, port=settings.QDRANT_PORT)

COLLECTION_NAME = "medai_documents"

async def init_vector_db():
    """
    Initializes the Qdrant collection if it does not already exist.
    Configured for Gemini 'text-embedding-004' output dimensions (768).
    """
    try:
        collections = await qdrant_client.get_collections()
        exists = any(c.name == COLLECTION_NAME for c in collections.collections)
        
        if not exists:
            await qdrant_client.create_collection(
                collection_name=COLLECTION_NAME,
                vectors_config=models.VectorParams(
                    size=768,  # Exact dimension size for Gemini's models
                    distance=models.Distance.COSINE
                )
            )
            print(f"Successfully initialized Qdrant collection: {COLLECTION_NAME}")
    except Exception as e:
        print(f"Error initializing vector database collection: {e}")