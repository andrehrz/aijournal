from sqlalchemy import Column, Integer, String, Text, ForeignKey, DateTime, func
from app.db.session import Base
from sqlalchemy.orm import relationship

class JournalEntry(Base):
    __tablename__ = "journal_entries"

    id = Column(Integer, primary_key=True, index=True)
    user_id = Column(Integer, ForeignKey("users.id"), nullable=False)
    content = Column(Text, nullable=False)
    ai_summary = Column(Text)
    sentiment = Column(String)
    created_at = Column(DateTime(timezone=True), server_default=func.now())

    user = relationship("User", back_populates="entries")