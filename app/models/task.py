from sqlalchemy import String, Boolean, Integer, DateTime, ForeignKey, Text, Date
from sqlalchemy.orm import Mapped, mapped_column, relationship
from sqlalchemy.sql import func
from datetime import datetime, date
from app.core.database import Base
from typing import List

class TaskAssignment(Base):
    __tablename__ = "task_assignments_tb"
    
    id: Mapped[int] = mapped_column(Integer, primary_key=True, index=True, autoincrement=True)
    task_id: Mapped[int] = mapped_column(Integer, ForeignKey("task_tb.id", ondelete="CASCADE"), nullable=False)
    employee_id: Mapped[int] = mapped_column(Integer, ForeignKey("employee_tb.id", ondelete="CASCADE"), nullable=False)
    is_leader: Mapped[bool] = mapped_column(Boolean, default=False)
    
    # Relationships
    task = relationship("Task", back_populates="assignments")
    employee = relationship("Employee")

class TaskImage(Base):
    __tablename__ = "task_images_tb"
    
    id: Mapped[int] = mapped_column(Integer, primary_key=True, index=True, autoincrement=True)
    task_id: Mapped[int] = mapped_column(Integer, ForeignKey("task_tb.id", ondelete="CASCADE"), nullable=False)
    image_path: Mapped[str] = mapped_column(String(500), nullable=False)
    caption: Mapped[str] = mapped_column(String(200), nullable=True)
    
    # Relationships
    task = relationship("Task", back_populates="images")

class Task(Base):
    __tablename__ = "task_tb"

    id: Mapped[int] = mapped_column(Integer, primary_key=True, index=True, autoincrement=True)
    
    title: Mapped[str] = mapped_column(String(255), nullable=False)
    description: Mapped[str] = mapped_column(Text, nullable=True)
    
    # Timeline
    start_date: Mapped[date] = mapped_column(Date, nullable=True)
    end_date: Mapped[date] = mapped_column(Date, nullable=True)
    status_date: Mapped[date] = mapped_column(Date, nullable=True) # Reflects date based on status (e.g. completion)
    
    # Links
    task_type_id: Mapped[int] = mapped_column(Integer, ForeignKey("task_types.id"), nullable=True)
    project_id: Mapped[int] = mapped_column(Integer, ForeignKey("project_tb.id", ondelete="CASCADE"), nullable=True)
    site_id: Mapped[int] = mapped_column(Integer, ForeignKey("sites.id", ondelete="CASCADE"), nullable=True)
    client_id: Mapped[int] = mapped_column(Integer, ForeignKey("client_tb.id"), nullable=True)
    
    # Status
    status_id: Mapped[int] = mapped_column(Integer, ForeignKey("status_tb.id"), nullable=True)
    priority: Mapped[str] = mapped_column(String(50), nullable=True, default="Medium") # Low, Medium, High, Urgent
    
    is_active: Mapped[bool] = mapped_column(Boolean, default=True)

    # Audit
    created_by: Mapped[int] = mapped_column(Integer, nullable=True)
    created_at: Mapped[datetime] = mapped_column(DateTime(timezone=True), server_default=func.now())
    last_updated_by: Mapped[int] = mapped_column(Integer, nullable=True)
    last_updated_at: Mapped[datetime] = mapped_column(DateTime(timezone=True), server_default=func.now(), onupdate=func.now())

    # Relationships
    task_type = relationship("TaskType")
    project = relationship("Project")
    site = relationship("Site")
    client = relationship("Client")
    status_rel = relationship("Status")
    assignments = relationship("TaskAssignment", back_populates="task", cascade="all, delete-orphan")
    images = relationship("TaskImage", back_populates="task", cascade="all, delete-orphan")
