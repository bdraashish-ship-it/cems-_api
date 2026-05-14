from sqlalchemy import String, Boolean, Integer, DateTime, Text, ForeignKey, Numeric
from sqlalchemy.orm import Mapped, mapped_column, relationship
from sqlalchemy.sql import func
from app.core.database import Base


class DailyProgress(Base):
    __tablename__ = "daily_progress_tb"

    id: Mapped[int] = mapped_column(Integer, primary_key=True, index=True, autoincrement=True)

    # Core Info
    date: Mapped[str] = mapped_column(String(20), nullable=False)
    work_done: Mapped[str] = mapped_column(Text, nullable=True)
    manpower_count: Mapped[int] = mapped_column(Integer, nullable=True, default=0)
    materials_used: Mapped[str] = mapped_column(Text, nullable=True)
    issues: Mapped[str] = mapped_column(Text, nullable=True)
    weather: Mapped[str] = mapped_column(String(100), nullable=True)       # Sunny, Cloudy, Rainy
    percentage_complete: Mapped[float] = mapped_column(Numeric(5, 2), nullable=True, default=0)
    notes: Mapped[str] = mapped_column(Text, nullable=True)

    # FK
    project_id: Mapped[int] = mapped_column(Integer, ForeignKey("project_tb.id"), nullable=False)
    site_id: Mapped[int] = mapped_column(Integer, ForeignKey("sites.id"), nullable=True)

    # Status
    is_active: Mapped[bool] = mapped_column(Boolean, default=True)

    # Audit Fields
    created_by: Mapped[int] = mapped_column(Integer, nullable=True)
    created_at: Mapped[DateTime] = mapped_column(DateTime(timezone=True), server_default=func.now())
    last_updated_by: Mapped[int] = mapped_column(Integer, nullable=True)
    last_updated_at: Mapped[DateTime] = mapped_column(DateTime(timezone=True), server_default=func.now(), onupdate=func.now())

    # Relationships
    project_rel = relationship("Project", back_populates="daily_progress", lazy="joined")
    site = relationship("Site", back_populates="daily_progress")
