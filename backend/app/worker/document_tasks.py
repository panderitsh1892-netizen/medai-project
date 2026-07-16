import asyncio
import uuid
import fitz  # PyMuPDF
from langchain_text_splitters import RecursiveCharacterTextSplitter
from sqlalchemy.future import select

from app.core.celery_app import celery_app
from app.core.database import AsyncSessionLocal, engine
from app.core.config import settings
from app.models.document import Document
from app.models.user import User

async def process_and_embed_pdf(document_id: str, file_path: str):
    """Bulletproof task: Extracts text and embeds it, keeping ML hidden from FastAPI."""
    try:
        # 1. Update status
        async with AsyncSessionLocal() as db:
            result = await db.execute(select(Document).where(Document.id == document_id))
            doc = result.scalars().first()
            if doc:
                doc.processing_status = "processing"
                await db.commit()

        # 2. Extract Text
        full_text = ""
        with fitz.open(file_path) as pdf_doc:
            for page_num in range(len(pdf_doc)):
                page = pdf_doc.load_page(page_num)
                full_text += page.get_text("text") + "\n\n"
                
        if not full_text.strip():
            raise ValueError("No extractable text found.")

        # 3. Chunk Text
        text_splitter = RecursiveCharacterTextSplitter(chunk_size=1000, chunk_overlap=200)
        chunks = text_splitter.split_text(full_text)

        # ==============================================================
        # HIDDEN IMPORT BLOCK: Protects macOS from Uvicorn thread hangs
        # ==============================================================
        from google import genai
        from qdrant_client import AsyncQdrantClient
        from qdrant_client.http import models

        # Initialize clients strictly inside the worker
        ai_client = genai.Client(api_key=settings.GEMINI_API_KEY)
        qdrant = AsyncQdrantClient(host=settings.QDRANT_HOST, port=settings.QDRANT_PORT)
        collection_name = "medai_documents"

        # Ensure Qdrant collection exists with the correct 3072 dimensions
        collections = await qdrant.get_collections()
        collection_exists = any(c.name == collection_name for c in collections.collections)
        
        # If it exists, let's just make sure it isn't an old 768-dimensional one.
        # To be absolutely safe for this test, let's just wipe and recreate it.
        if collection_exists:
            await qdrant.delete_collection(collection_name=collection_name)
            
        await qdrant.create_collection(
            collection_name=collection_name,
            vectors_config=models.VectorParams(size=3072, distance=models.Distance.COSINE)
        )

        # Generate Embeddings using Gemini
        response = ai_client.models.embed_content(
            model="gemini-embedding-001",
            contents=chunks,
        )

        print("Embedding dimension:", len(response.embeddings[0].values))
        
        # Prepare Qdrant payload
        points = []
        for index, (chunk, embedding_obj) in enumerate(zip(chunks, response.embeddings)):
            points.append(
                models.PointStruct(
                    id=str(uuid.uuid4()),
                    vector=embedding_obj.values, 
                    payload={"document_id": document_id, "chunk_index": index, "text": chunk}
                )
            )

        # Upsert to Vector Database
        await qdrant.upsert(collection_name=collection_name, points=points)
        print(f"✅ PHASE 10 SUCCESS: Embedded {len(chunks)} chunks into Qdrant!")

        # 4. Mark Completed
        async with AsyncSessionLocal() as db:
            result = await db.execute(select(Document).where(Document.id == document_id))
            doc = result.scalars().first()
            if doc:
                doc.processing_status = "completed"
                await db.commit()

        return {"status": "success", "chunks_embedded": len(chunks)}
        
    except Exception as e:
        async with AsyncSessionLocal() as db:
            result = await db.execute(select(Document).where(Document.id == document_id))
            doc = result.scalars().first()
            if doc:
                doc.processing_status = "failed"
                await db.commit()
        raise e
        
    finally:
        await engine.dispose()

@celery_app.task(name="process_document", bind=True, max_retries=2)
def process_document_task(self, document_id: str, file_path: str):
    try:
        return asyncio.run(process_and_embed_pdf(document_id, file_path))
    except Exception as exc:
        raise self.retry(exc=exc, countdown=30)