import os
import aiofiles
from fastapi import APIRouter, Depends, UploadFile, File, HTTPException, status
from sqlalchemy.ext.asyncio import AsyncSession
from app.core.database import get_db
from app.api.deps import get_current_user
from app.models.user import User
from app.models.document import Document

router = APIRouter()

# Define allowed file types for medical context
ALLOWED_CONTENT_TYPES = ["application/pdf", "image/jpeg", "image/png"]
UPLOAD_DIR = "uploads"

# Ensure the root upload directory exists
os.makedirs(UPLOAD_DIR, exist_ok=True)

@router.post("/upload")
async def upload_document(
    file: UploadFile = File(...),
    db: AsyncSession = Depends(get_db),
    current_user: User = Depends(get_current_user)
):
    """
    Upload a medical document (PDF or Image).
    Requires a valid JWT token.
    """
    # 1. Validate file type
    if file.content_type not in ALLOWED_CONTENT_TYPES:
        raise HTTPException(
            status_code=status.HTTP_400_BAD_REQUEST,
            detail=f"File type {file.content_type} not supported. Use PDF, JPEG, or PNG."
        )

    # 2. Create a user-specific upload directory to avoid file collisions
    user_upload_dir = os.path.join(UPLOAD_DIR, current_user.id)
    os.makedirs(user_upload_dir, exist_ok=True)

    # 3. Save the file securely to disk
    file_path = os.path.join(user_upload_dir, file.filename)
    
    # Use aiofiles for asynchronous file writing so we don't block the API
    try:
        async with aiofiles.open(file_path, 'wb') as out_file:
            # Read chunks to avoid memory issues with large PDFs
            while content := await file.read(1024 * 1024):  # 1MB chunks
                await out_file.write(content)
    except Exception as e:
        raise HTTPException(status_code=500, detail="Could not save file to disk.")
    finally:
        await file.close()

    # 4. Save metadata to the database
    new_doc = Document(
        filename=file.filename,
        file_path=file_path,
        content_type=file.content_type,
        user_id=current_user.id
    )
    
    db.add(new_doc)
    await db.commit()
    await db.refresh(new_doc)

    return {
        "id": new_doc.id,
        "filename": new_doc.filename,
        "status": new_doc.processing_status,
        "message": "Document uploaded successfully."
    }