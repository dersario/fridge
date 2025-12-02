from fastapi import APIRouter, Request


router = APIRouter(prefix="/fridge", tags=["Холодильник"])


@router.post("/open", summary="Открыть холодильник")
async def open_fridge(req: Request):
    req.app.state.is_open = True
    return "Холодильник открыт"


@router.post("/close", summary="Закрыть холодильник")
async def close_fridge(req: Request):
    req.app.state.is_open = False
    return "Холодильник закрыт"
