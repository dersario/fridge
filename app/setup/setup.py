import logging
import logging.config
from contextlib import asynccontextmanager
from typing import cast

from fastapi import FastAPI
from fastapi.middleware.cors import CORSMiddleware

from app.setup.db import DatabaseManager
from app.setup.settings import AppSettings

logger = logging.getLogger(__name__)


def setup_app():
    app = FastAPI(
        title="Digital Bridge",
        lifespan=app_lifetime,
    )

    app.add_middleware(
        CORSMiddleware,
        allow_origins=["*"],
        allow_methods=["*"],
        allow_headers=["*"],
        allow_credentials=True,
    )

    settings = AppSettings()

    app.state.db_manager = DatabaseManager(settings.db_url)

    return app


@asynccontextmanager
async def app_lifetime(app: FastAPI):
    db_manager = cast(DatabaseManager, app.state.db_manager)

    logger.info("Starting")

    await db_manager.initialize()
    logger.info("Started")

    yield
    logger.info("Stopping app")
    await db_manager.dispose()
    logger.info("Stoped.")
