from typing import Optional, Any, Dict
from datetime import datetime
from sqlalchemy import BigInteger, String, ForeignKey, TIMESTAMP, text, JSON
from sqlalchemy.orm import Mapped, mapped_column, relationship
from db.base import Base

class AuditLog(Base):
    __tablename__ = "audit_logs"

    id: Mapped[int] = mapped_column(BigInteger, primary_key=True, autoincrement=True)
    actor_id: Mapped[Optional[int]] = mapped_column(BigInteger, ForeignKey("users.id", ondelete="SET NULL"))
    action: Mapped[Optional[str]] = mapped_column(String(100))
    entity_type: Mapped[Optional[str]] = mapped_column(String(50))
    entity_id: Mapped[Optional[int]] = mapped_column(BigInteger)
    old_value: Mapped[Optional[Dict[str, Any]]] = mapped_column(JSON)
    new_value: Mapped[Optional[Dict[str, Any]]] = mapped_column(JSON)
    created_at: Mapped[datetime] = mapped_column(TIMESTAMP, server_default=text("CURRENT_TIMESTAMP"))

    # Relationship
    actor: Mapped[Optional["User"]] = relationship("User")
