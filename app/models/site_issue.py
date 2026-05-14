from sqlalchemy import String, Boolean, Integer, DateTime, Text, ForeignKey
from sqlalchemy.orm import Mapped, mapped_column, relationship
from sqlalchemy.sql import func
from app.core.database import Base


class SiteIssue(Base):
    __tablename__ = "site_issue_tb"

    id: Mapped[int] = mapped_column(Integer, primary_key=True, index=True, autoincrement=True)

    # Core Info
    title: Mapped[str] = mapped_column(String(300), nullable=False)
    description: Mapped[str] = mapped_column(Text, nullable=True)
    severity: Mapped[str] = mapped_column(String(20), default="medium", nullable=False)  # low|medium|high|critical
    status: Mapped[str] = mapped_column(String(20), default="open", nullable=False)      # open|in_progress|resolved|closed
    reported_by: Mapped[str] = mapped_column(String(200), nullable=True)
    resolved_by: Mapped[str] = mapped_column(String(200), nullable=True)
    resolution_notes: Mapped[str] = mapped_column(Text, nullable=True)

    # FK
    project_id: Mapped[int] = mapped_column(Integer, ForeignKey("project_tb.id"), nullable=False)

    # Active flag
    is_active: Mapped[bool] = mapped_column(Boolean, default=True)

    # Audit Fields
    created_by: Mapped[int] = mapped_column(Integer, nullable=True)
    created_at: Mapped[DateTime] = mapped_column(DateTime(timezone=True), server_default=func.now())
    last_updated_by: Mapped[int] = mapped_column(Integer, nullable=True)
    last_updated_at: Mapped[DateTime] = mapped_column(DateTime(timezone=True), server_default=func.now(), onupdate=func.now())

    # Relationships
    project_rel = relationship("Project", back_populates="site_issues", lazy="joined")
