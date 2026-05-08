from sqlalchemy import Column, String, JSON, DateTime, Enum as SAEnum
from sqlalchemy.dialects.postgresql import UUID
from sqlalchemy.orm import DeclarativeBase
import uuid, datetime

class Base(DeclarativeBase):
    pass

class Document(Base):
    __tablename__ = "documents"
    id = Column(UUID(as_uuid=True), primary_key=True, default=uuid.uuid4)
    filename = Column(String, nullable=False)
    doc_type = Column(String, nullable=False)       # aadhaar, passport, etc.
    status = Column(String, default="pending")      # pending, processing, done, failed
    raw_text = Column(String, nullable=True)
    extracted_fields = Column(JSON, nullable=True)  # flexible per doc type
    created_at = Column(DateTime, default=datetime.datetime.utcnow)
    updated_at = Column(DateTime, onupdate=datetime.datetime.utcnow)