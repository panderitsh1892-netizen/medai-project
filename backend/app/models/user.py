from sqlalchemy import Column, String, Boolean, DateTime
from sqlalchemy.sql import func
from app.core.database import Base
import uuid

def generate_uuid():
    return str(uuid.uuid4())

class User(Base):
    __tablename__ = "users"

    # We use UUIDs instead of auto-incrementing integers (1, 2, 3) for security.
    # It prevents attackers from guessing user IDs or knowing how many users we have.
    id = Column(String, primary_key=True, default=generate_uuid, index=True)
    
    email = Column(String, unique=True, index=True, nullable=False)
    hashed_password = Column(String, nullable=False)
    
    # Roles: "patient", "doctor", "admin"
    role = Column(String, default="patient", nullable=False)
    is_active = Column(Boolean, default=True)
    
    # Audit timestamps
    created_at = Column(DateTime(timezone=True), server_default=func.now())
    updated_at = Column(DateTime(timezone=True), onupdate=func.now())