from sqlalchemy import delete, select
from sqlalchemy.ext.asyncio import AsyncSession

from app.models.product_model import ProductModel
from app.schemas.product import Product


class ProductRepository:
    async def put_in_fridge(
        self, product: Product, session: AsyncSession
    ) -> ProductModel:
        product = ProductModel(**product.model_dump())
        session.add(product)
        await session.commit()
        await session.refresh(product)
        return product

    async def get_all(self, session: AsyncSession) -> list[ProductModel]:
        stmt = select(ProductModel)
        result = await session.execute(stmt)
        # scalars().all() вернёт список ProductModel
        return list(result.scalars().all())

    async def delete(self, product_id: int, session: AsyncSession) -> None:
        stmt = delete(ProductModel).where(ProductModel.id == product_id)
        await session.execute(stmt)
        await session.commit()
