from datetime import datetime

from sqlalchemy import Enum as SQLEnum
from sqlalchemy.orm import Mapped, mapped_column

from app.schemas.enums import Category, ProductStatus, Unit
from app.setup.db import Base


class ProductModel(Base):
    __tablename__ = "products"

    id: Mapped[int] = mapped_column(primary_key=True)
    name: Mapped[str]
    category: Mapped[Category]
    quantity: Mapped[int]
    unit: Mapped[Unit] = mapped_column(SQLEnum(Unit))
    status: Mapped[ProductStatus]
    purchase_date: Mapped[datetime]
    expiration_date: Mapped[datetime] = mapped_column(nullable=True)
