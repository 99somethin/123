from sqlalchemy.orm import mapped_column, MappedColumn, Relationship
from sqlalchemy import Integer, String

from app.database import Base

from typing import TYPE_CHECKING

if TYPE_CHECKING:
    from app.models.bookings import Booking

class User(Base):
    __tablename__ = "users"

    id: MappedColumn[int] = mapped_column(Integer, primary_key=True)
    email: MappedColumn[str] = mapped_column(String, nullable=False)
    hashed_password: MappedColumn[str] = mapped_column(String, nullable=False)

    booking: MappedColumn["Booking"] = Relationship("Booking", back_populates="user")
