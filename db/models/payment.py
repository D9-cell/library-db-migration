from typing import Optional
from decimal import Decimal
from datetime import datetime
from sqlalchemy import BigInteger, String, ForeignKey, TIMESTAMP, DECIMAL
from sqlalchemy.orm import Mapped, mapped_column, relationship
from db.base import Base

class Payment(Base):
    __tablename__ = "payments"

    id: Mapped[int] = mapped_column(BigInteger, primary_key=True, autoincrement=True)
    fine_id: Mapped[int] = mapped_column(BigInteger, ForeignKey("fines.id"))
    amount: Mapped[Decimal] = mapped_column(DECIMAL(10, 2))
    mode: Mapped[Optional[str]] = mapped_column(String(20))
    status: Mapped[Optional[str]] = mapped_column(String(20))
    paid_at: Mapped[Optional[datetime]] = mapped_column(TIMESTAMP)

    # Relationships
    fine: Mapped["Fine"] = relationship("Fine", back_populates="payments")
