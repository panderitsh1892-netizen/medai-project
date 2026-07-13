import os
import json
import asyncio
import fitz  # PyMuPDF
from langchain_text_splitters import RecursiveCharacterTextSplitter
from sqlalchemy.future import select

from app.core.celery_app import celery_app
from app.core.database import AsyncSessionLocal, engine
from app.models.document import Document
from app.models.user import User  # Required so SQLAlchemy recognizes the foreign key

async def run_document_processing(document_id: str, file_path: str):
    """Wraps all async database and processing logic into a single event loop."""
    try:
        # 1. Update status to 'processing'
        async with AsyncSessionLocal() as db:
            result = await db.execute(select(Document).where(Document.id == document_id))
            doc = result.scalars().first()
            if doc:
                doc.processing_status = "processing"
                await db.commit()
        
        # 2. Extract text using PyMuPDF
        full_text = ""
        with fitz.open(file_path) as pdf_document:
            for page_num in range(len(pdf_document)):
                page = pdf_document.load_page(page_num)
                full_text += page.get_text("text") + "\n\n"
        
        if not full_text.strip():
            raise ValueError("No extractable text found in document.")

        # 3. Chunk the text using Langchain
        text_splitter = RecursiveCharacterTextSplitter(
            chunk_size=1000,
            chunk_overlap=200,
            length_function=len,
            separators=["\n\n", "\n", " ", ""]
        )
        chunks = text_splitter.split_text(full_text)
        
        # 4. Save chunks locally (For Phase 9 testing before Vector DB)
        chunk_file_path = f"{file_path}_chunks.json"
        with open(chunk_file_path, "w") as f:
            json.dump({"document_id": document_id, "chunks": chunks}, f)
        
        # 5. Mark as completed
        async with AsyncSessionLocal() as db:
            result = await db.execute(select(Document).where(Document.id == document_id))
            doc = result.scalars().first()
            if doc:
                doc.processing_status = "completed"
                await db.commit()
                
        return {"status": "success", "chunks_created": len(chunks)}
        
    except Exception as e:
        # Mark as failed if an error occurs
        async with AsyncSessionLocal() as db:
            result = await db.execute(select(Document).where(Document.id == document_id))
            doc = result.scalars().first()
            if doc:
                doc.processing_status = "failed"
                await db.commit()
        raise e
        
    finally:
        # CRITICAL: Dispose of the database connection pool before the event loop dies
        await engine.dispose()

@celery_app.task(name="process_document", bind=True, max_retries=2)
def process_document_task(self, document_id: str, file_path: str):
    """
    Synchronous Celery task that fires up exactly one async event loop.
    """
    try:
        return asyncio.run(run_document_processing(document_id, file_path))
    except Exception as exc:
        raise self.retry(exc=exc, countdown=30)