from sqlalchemy import String, Integer, DateTime, Boolean
from sqlalchemy.orm import Mapped, mapped_column
from sqlalchemy.sql import func
from datetime import datetime
from app.core.database import Base

class Status(Base):
    __tablename__ = "status_tb"

    id: Mapped[int] = mapped_column(Integer, primary_key=True, index=True, autoincrement=True)
    name: Mapped[str] = mapped_column(String(50), nullable=False, unique=True)
    description: Mapped[str] = mapped_column(String(200), nullable=True)
    module: Mapped[str] = mapped_column(String(50), nullable=True) # To identify which module it belongs to (e.g., 'site', 'project')
    color_code: Mapped[str] = mapped_column(String(20), nullable=True, default="#6366f1")
    is_active: Mapped[bool] = mapped_column(Boolean, default=True)
    
    # Audit Fields
    created_by: Mapped[int] = mapped_column(Integer, nullable=True)
    created_at: Mapped[datetime] = mapped_column(DateTime(timezone=True), server_default=func.now())
    last_updated_by: Mapped[int] = mapped_column(Integer, nullable=True)
    last_updated_at: Mapped[datetime] = mapped_column(DateTime(timezone=True), server_default=func.now(), onupdate=func.now())
