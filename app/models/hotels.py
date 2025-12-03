from sqlalchemy.orm import mapped_column, MappedColumn, Relationship
from sqlalchemy import Integer, String, JSON

from app.database import Base

from typing import List, TYPE_CHECKING

if TYPE_CHECKING:
    from app.models.rooms import Room

class Hotel(Base):
    __tablename__ = "hotels"

    id: MappedColumn[int] = mapped_column(Integer, primary_key=True)

    name: MappedColumn[str] = mapped_column(String, nullable=False)
    location: MappedColumn[str] = mapped_column(String, nullable=False)

    services: MappedColumn[List[dict]] = mapped_column(JSON, nullable=True)
    rooms_quantity: MappedColumn[int] = mapped_column(Integer, nullable=True)
    image_id: MappedColumn[int] = mapped_column(Integer, nullable=True)

    room: MappedColumn["Room"] = Relationship("Room", back_populates="hotel")
