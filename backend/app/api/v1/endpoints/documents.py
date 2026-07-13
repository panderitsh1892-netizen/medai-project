import os
import aiofiles
from fastapi import APIRouter, Depends, UploadFile, File, HTTPException, status
from sqlalchemy.ext.asyncio import AsyncSession

from app.core.database import get_db
from app.api.deps import get_current_user
from app.models.user import User
from app.models.document import Document
from app.worker.document_tasks import process_document_task

router = APIRouter()

# Define allowed file types for medical context
ALLOWED_CONTENT_TYPES = [
    "application/pdf",
    "image/jpeg",
    "image/png",
]

UPLOAD_DIR = "uploads"

# Ensure the root upload directory exists
os.makedirs(UPLOAD_DIR, exist_ok=True)


@router.post("/upload")
async def upload_document(
    file: UploadFile = File(...),
    db: AsyncSession = Depends(get_db),
    current_user: User = Depends(get_current_user),
):
    """
    Upload a medical document (PDF or Image).
    Requires a valid JWT token.
    """

    # 1. Validate file type
    if file.content_type not in ALLOWED_CONTENT_TYPES:
        raise HTTPException(
            status_code=status.HTTP_400_BAD_REQUEST,
            detail=f"File type {file.content_type} not supported. Use PDF, JPEG, or PNG.",
        )

    # 2. Create a user-specific upload directory
    user_upload_dir = os.path.join(UPLOAD_DIR, str(current_user.id))
    os.makedirs(user_upload_dir, exist_ok=True)

    # 3. Save the file asynchronously
    file_path = os.path.join(user_upload_dir, file.filename)

    try:
        async with aiofiles.open(file_path, "wb") as out_file:
            while content := await file.read(1024 * 1024):  # 1 MB chunks
                await out_file.write(content)
    except Exception:
        raise HTTPException(
            status_code=status.HTTP_500_INTERNAL_SERVER_ERROR,
            detail="Could not save file to disk.",
        )
    finally:
        await file.close()

    # 4. Save metadata to the database
    new_doc = Document(
        filename=file.filename,
        file_path=file_path,
        content_type=file.content_type,
        user_id=current_user.id,
        processing_status="pending",
    )

    db.add(new_doc)
    await db.commit()
    await db.refresh(new_doc)

    # 5. Trigger Celery background task
    process_document_task.delay(
        document_id=new_doc.id,
        file_path=new_doc.file_path,
    )

    return {
        "id": new_doc.id,
        "filename": new_doc.filename,
        "status": new_doc.processing_status,
        "message": "Document uploaded successfully. Processing started in the background.",
    }