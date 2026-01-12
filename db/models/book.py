from typing import List, Optional
from datetime import datetime
from sqlalchemy import BigInteger, String, TIMESTAMP, text
from sqlalchemy.orm import Mapped, mapped_column, relationship
from db.base import Base

class Book(Base):
    __tablename__ = "books"

    id: Mapped[int] = mapped_column(BigInteger, primary_key=True, autoincrement=True)
    isbn: Mapped[Optional[str]] = mapped_column(String(20))
    title: Mapped[Optional[str]] = mapped_column(String(255))
    publisher: Mapped[Optional[str]] = mapped_column(String(100))
    edition: Mapped[Optional[str]] = mapped_column(String(50))
    category: Mapped[Optional[str]] = mapped_column(String(100))
    language: Mapped[Optional[str]] = mapped_column(String(50))
    created_at: Mapped[datetime] = mapped_column(TIMESTAMP, server_default=text("CURRENT_TIMESTAMP"))

    # Relationships
    authors: Mapped[List["BookAuthor"]] = relationship("BookAuthor", back_populates="book")
    copies: Mapped[List["BookCopy"]] = relationship("BookCopy", back_populates="book")
    reservations: Mapped[List["Reservation"]] = relationship("Reservation", back_populates="book")
