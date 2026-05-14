from sqlalchemy import String, Boolean, Integer, DateTime, ForeignKey, UniqueConstraint
from sqlalchemy.orm import Mapped, mapped_column, relationship
from sqlalchemy.sql import func
from datetime import datetime
from app.core.database import Base


class ProjectMember(Base):
    """Junction table linking employees to projects with a role/position."""
    __tablename__ = "project_member_tb"
    __table_args__ = (
        UniqueConstraint("project_id", "employee_id", name="uq_project_employee"),
    )

    id: Mapped[int] = mapped_column(Integer, primary_key=True, index=True, autoincrement=True)

    project_id: Mapped[int] = mapped_column(Integer, ForeignKey("project_tb.id", ondelete="CASCADE"), nullable=False)
    employee_id: Mapped[int] = mapped_column(Integer, ForeignKey("employee_tb.id", ondelete="CASCADE"), nullable=False)

    role_in_project: Mapped[str] = mapped_column(String(100), nullable=True)   # e.g. "Site Engineer", "Project Manager"
    is_leader: Mapped[bool] = mapped_column(Boolean, default=False)
    is_active: Mapped[bool] = mapped_column(Boolean, default=True)

    # Audit
    created_by: Mapped[int] = mapped_column(Integer, nullable=True)
    created_at: Mapped[datetime] = mapped_column(DateTime(timezone=True), server_default=func.now())
    last_updated_by: Mapped[int] = mapped_column(Integer, nullable=True)
    last_updated_at: Mapped[datetime] = mapped_column(DateTime(timezone=True), server_default=func.now(), onupdate=func.now())

    # Relationships
    project_rel = relationship("Project", back_populates="members", lazy="joined")
    employee_rel = relationship("Employee", lazy="joined")
