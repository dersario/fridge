from typing import Annotated, cast

from fastapi import Depends, HTTPException, Request, status
from sqlalchemy.ext.asyncio import AsyncSession

from app.services.product_service import ProductService
from app.setup.db import DatabaseManager


async def fridge_is_open(request: Request):
    is_open = request.app.state.is_open
    if not (is_open):
        raise HTTPException(status.HTTP_409_CONFLICT, "Холодильник закрыт")
    return is_open


def product_service(request: Request):
    return cast(ProductService, request.app.state.product_service)


async def session(request: Request):
    db_manager = cast(DatabaseManager, request.app.state.db_manager)
    async with db_manager.get_session() as session:
        yield session


SessionDep = Annotated[AsyncSession, Depends(session)]
ProductServiceDep = Annotated[ProductService, Depends(product_service)]
