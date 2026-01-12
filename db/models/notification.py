from typing import Optional
from datetime import datetime
from sqlalchemy import BigInteger, String, ForeignKey, TIMESTAMP, text, Text
from sqlalchemy.orm import Mapped, mapped_column, relationship
from db.base import Base

class Notification(Base):
    __tablename__ = "notifications"

    id: Mapped[int] = mapped_column(BigInteger, primary_key=True, autoincrement=True)
    user_id: Mapped[int] = mapped_column(BigInteger, ForeignKey("users.id"))
    type: Mapped[Optional[str]] = mapped_column(String(20))
    message: Mapped[Optional[str]] = mapped_column(Text)
    status: Mapped[Optional[str]] = mapped_column(String(20))
    created_at: Mapped[datetime] = mapped_column(TIMESTAMP, server_default=text("CURRENT_TIMESTAMP"))

    # Relationship
    user: Mapped["User"] = relationship("User")
