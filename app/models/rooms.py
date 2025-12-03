from sqlalchemy.orm import mapped_column, MappedColumn, Relationship
from sqlalchemy import Integer, String, JSON, ForeignKey

from app.database import Base

from typing import List, TYPE_CHECKING

if TYPE_CHECKING:
    from app.models.bookings import Booking
    from app.models.hotels import Hotel
    

class Room(Base):
    __tablename__ = "rooms"

    id: MappedColumn[int] = mapped_column(Integer, primary_key=True)

    name: MappedColumn[str] = mapped_column(String, nullable=True)
    description: MappedColumn[str] = mapped_column(String, nullable=True)

    price: MappedColumn[int] = mapped_column(Integer, nullable=True)
    services: MappedColumn[List[dict]] = mapped_column(JSON, nullable=True)
    quantity: MappedColumn[int] = mapped_column(Integer, nullable=True)
    image_id: MappedColumn[int] = mapped_column(Integer, nullable=True)

    booking: MappedColumn["Booking"] = Relationship("Booking", back_populates="room")

    hotel_id: MappedColumn[int] = mapped_column(Integer, ForeignKey("hotels.id"), nullable=False)
    hotel: MappedColumn["Hotel"] = Relationship("Hotel", back_populates="room")
