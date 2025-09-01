# models.py
from sqlalchemy import Column, Integer, String, Boolean, Date, ForeignKey, DateTime, BigInteger, Text
from sqlalchemy.ext.declarative import declarative_base
from sqlalchemy.orm import relationship
from datetime import datetime

# Base class for declarative models
Base = declarative_base()

# Database models
class User(Base):
    __tablename__ = "users"
    id = Column(BigInteger, primary_key=True)
    telegram_username = Column(String, unique=True)
    full_name = Column(String, nullable=False)
    is_teamlead = Column(Boolean, default=False)
    earnings = Column(Integer, default=0)
    tasks = relationship("Task", back_populates="assignee_user")

class Task(Base):
    __tablename__ = "tasks"
    id = Column(Integer, primary_key=True, index=True)
    title = Column(String, nullable=False)
    description = Column(Text)
    deadline = Column(Date)
    is_urgent = Column(Boolean, default=False)
    complexity = Column(Integer)
    assignee_id = Column(BigInteger, ForeignKey("users.id"))
    status = Column(String, default="in_exchange")
    rating = Column(Integer)
    created_at = Column(DateTime, default=datetime.utcnow)
    assignee_user = relationship("User", back_populates="tasks")
