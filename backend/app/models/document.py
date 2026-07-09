from sqlalchemy import Column, String, ForeignKey, DateTime
from sqlalchemy.sql import func
from app.core.database import Base
import uuid

def generate_uuid():
    return str(uuid.uuid4())

class Document(Base):
    __tablename__ = "documents"

    id = Column(String, primary_key=True, default=generate_uuid, index=True)
    filename = Column(String, nullable=False)
    file_path = Column(String, nullable=False)
    content_type = Column(String, nullable=False)
    
    # Link the document to the user who uploaded it
    user_id = Column(String, ForeignKey("users.id", ondelete="CASCADE"), nullable=False)
    
    # Metadata for the AI pipeline (we will use these in later phases)
    processing_status = Column(String, default="pending") # pending, processing, completed, failed
    
    created_at = Column(DateTime(timezone=True), server_default=func.now())