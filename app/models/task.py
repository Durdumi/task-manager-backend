from sqlalchemy import Column, Integer, String, DateTime, ForeignKey
from datetime import datetime
from app.db.base_class import Base

class Task(Base):
    __tablename__ = "tasks"

    id = Column(Integer, primary_key=True)
    title = Column(String)
    description = Column(String)
    status = Column(String, default="new")
    deadline = Column(DateTime)
    assigned_to = Column(Integer, ForeignKey("users.id"))
    create_at = Column(DateTime, default=datetime.utcnow)
    