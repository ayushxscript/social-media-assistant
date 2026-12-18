from datetime import datetime

from sqlalchemy import Column, DateTime, Integer, String, Text

from app.database.connection import Base


class History(Base):
    __tablename__ = "history"

    id = Column(Integer, primary_key=True, index=True)
    module = Column(String(50), nullable=False)  # calendar, captions or sentiment
    created_at = Column(DateTime, default=datetime.now)
    input_data = Column(Text, nullable=False)
    output_data = Column(Text, nullable=False)