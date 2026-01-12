from typing import Optional
from datetime import datetime
from sqlalchemy import BigInteger, String, ForeignKey, TIMESTAMP, text
from sqlalchemy.orm import Mapped, mapped_column, relationship
from db.base import Base

class Reservation(Base):
    __tablename__ = "reservations"

    id: Mapped[int] = mapped_column(BigInteger, primary_key=True, autoincrement=True)
    user_id: Mapped[int] = mapped_column(BigInteger, ForeignKey("users.id"))
    book_id: Mapped[int] = mapped_column(BigInteger, ForeignKey("books.id"))
    status: Mapped[Optional[str]] = mapped_column(String(20))
    created_at: Mapped[datetime] = mapped_column(TIMESTAMP, server_default=text("CURRENT_TIMESTAMP"))

    # Relationships
    user: Mapped["User"] = relationship("User")
    book: Mapped["Book"] = relationship("Book", back_populates="reservations")
