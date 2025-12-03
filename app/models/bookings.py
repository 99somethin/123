from sqlalchemy.orm import mapped_column, MappedColumn, Relationship
from sqlalchemy import Integer, DATE, ForeignKey

from app.database import Base

from datetime import date
from typing import TYPE_CHECKING, List

if TYPE_CHECKING:
    from app.models.users import User
    from app.models.rooms import Room


class Booking(Base):
    __tablename__ = "bookings"

    id: MappedColumn[int] = mapped_column(Integer, primary_key=True)

    date_to: MappedColumn[date] = mapped_column(DATE, nullable=False)
    date_from: MappedColumn[date] = mapped_column(DATE, nullable=False)

    price: MappedColumn[int] = mapped_column(Integer, nullable=True)
    total_cost: MappedColumn[int] = mapped_column(Integer, nullable=True)
    total_days: MappedColumn[int] = mapped_column(Integer, nullable=True)

    user_id: MappedColumn[int] = mapped_column(Integer, ForeignKey("users.id"), nullable=False)
    user: MappedColumn[List["User"]] = Relationship("User", back_populates="booking")

    room_id: MappedColumn[int] = mapped_column(Integer, ForeignKey("rooms.id"), nullable=False)
    room: MappedColumn[List["Room"]] = Relationship("Room", back_populates="booking")

