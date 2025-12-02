from sqlalchemy.ext.asyncio import AsyncSession

from app.models.product_model import ProductModel
from app.repositories.product_repository import ProductRepository
from app.schemas.product import Product


class ProductService:
    def __init__(self, repository: ProductRepository):
        self.__repository = repository

    async def put_in_fridge(
        self, product: Product, session: AsyncSession
    ) -> ProductModel:
        return await self.__repository.put_in_fridge(product, session)

    async def get_all(self, session: AsyncSession) -> list[ProductModel]:
        return await self.__repository.get_all(session)

    async def delete(self, product_id: int, session: AsyncSession) -> None:
        await self.__repository.delete(product_id, session)
