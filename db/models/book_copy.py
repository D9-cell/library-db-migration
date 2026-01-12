from typing import List, Optional
from datetime import datetime
from sqlalchemy import BigInteger, String, ForeignKey, TIMESTAMP, text, Index
from sqlalchemy.orm import Mapped, mapped_column, relationship
from db.base import Base

class BookCopy(Base):
    __tablename__ = "book_copies"

    id: Mapped[int] = mapped_column(BigInteger, primary_key=True, autoincrement=True)
    book_id: Mapped[int] = mapped_column(BigInteger, ForeignKey("books.id"))
    barcode: Mapped[str] = mapped_column(String(100), unique=True)
    rack_id: Mapped[int] = mapped_column(BigInteger, ForeignKey("racks.id"))
    status: Mapped[Optional[str]] = mapped_column(String(20))
    created_at: Mapped[datetime] = mapped_column(TIMESTAMP, server_default=text("CURRENT_TIMESTAMP"))

    # Relationships
    book: Mapped["Book"] = relationship("Book", back_populates="copies")
    rack: Mapped["Rack"] = relationship("Rack", back_populates="book_copies")
    transactions: Mapped[List["BorrowTransaction"]] = relationship("BorrowTransaction", back_populates="book_copy")

    # Indices
    __table_args__ = (
        Index("idx_book_copy_status", "book_id", "status"),
    )
