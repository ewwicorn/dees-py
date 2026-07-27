import uuid

from sqlalchemy import Column, String, ForeignKey, Text, Enum as SAEnum, Integer, DateTime, func
from sqlalchemy.dialects.postgresql import UUID

from app.db.base import Base
from app.core.enums import MessageType
    
class Message(Base):
    __tablename__ = "messages"
    id = Column(UUID(as_uuid=True), primary_key=True, default=uuid.uuid4)
    user_id = Column(UUID(as_uuid=True), ForeignKey("users.id"), nullable=True)
    chat_id = Column(UUID(as_uuid=True), ForeignKey("chats.id"), nullable=True)
    type = Column(SAEnum(MessageType), nullable=False)
    content = Column(String(4096), nullable=False)
    sent_at = Column(DateTime(timezone=True), nullable=False, server_default=func.now())
    edited_at = Column(DateTime(timezone=True), nullable=True)
    
