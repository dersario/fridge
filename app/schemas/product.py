from datetime import datetime
from typing import Annotated

from pydantic import BaseModel, Field, StringConstraints

from app.schemas.enums import Category, ProductStatus, Unit


class Product(BaseModel):
    """Схема продукта"""

    model_config = {"from_attributes": True}

    name: Annotated[str, StringConstraints(strip_whitespace=True, max_length=255)] = (
        None
    )
    category: Category
    quantity: int | None = Field(default=1, gt=0, description="Значение должно быть больше 0")
    unit: Unit = None
    status: ProductStatus = ProductStatus.FRESH
    purchase_date: datetime = datetime.now()
    expiration_date: datetime | None
