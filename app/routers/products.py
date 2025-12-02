from fastapi import APIRouter, Depends, HTTPException, status

from app.dependencies import ProductServiceDep, SessionDep, fridge_is_open
from app.models.product_model import ProductModel
from app.schemas.product import Product

router = APIRouter(prefix="/products", tags=["Продукты"])


@router.post(
    "/put",
    summary="Положить продукт в холодильник",
    dependencies=[Depends(fridge_is_open)],
)
async def add_product(
    product: Product, session: SessionDep, service: ProductServiceDep
):
    product_model: ProductModel = await service.put_in_fridge(product, session)
    return Product.model_validate(product_model)


@router.get(
    "",
    summary="Получить все продукты из холодильника",
    dependencies=[Depends(fridge_is_open)],
)
async def get_all_products(
    session: SessionDep,
    service: ProductServiceDep,
) -> list[Product]:
    products: list[ProductModel] = await service.get_all(session)
    return [Product.model_validate(p) for p in products]


@router.delete(
    "/{product_id}",
    summary="Удалить продукт из холодильника",
    status_code=status.HTTP_204_NO_CONTENT,
    dependencies=[Depends(fridge_is_open)],
)
async def delete_product(
    product_id: int,
    session: SessionDep,
    service: ProductServiceDep,
):
    # Можно проверить, что продукт существует (опционально)
    products = await service.get_all(session)
    if not any(p.id == product_id for p in products):
        raise HTTPException(
            status_code=status.HTTP_404_NOT_FOUND, detail="Продукт не найден"
        )
    await service.delete(product_id, session)
