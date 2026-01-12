from typing import Optional
from sqlalchemy import BigInteger, String, ForeignKey
from sqlalchemy.orm import Mapped, mapped_column, relationship
from db.base import Base

class BookAuthor(Base):
    __tablename__ = "book_authors"

    id: Mapped[int] = mapped_column(BigInteger, primary_key=True, autoincrement=True)
    book_id: Mapped[int] = mapped_column(BigInteger, ForeignKey("books.id", ondelete="CASCADE"))
    author_name: Mapped[Optional[str]] = mapped_column(String(100))

    # Relationship
    book: Mapped["Book"] = relationship("Book", back_populates="authors")
