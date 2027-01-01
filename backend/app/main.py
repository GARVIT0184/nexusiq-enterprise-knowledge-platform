"""FastAPI application entry point."""

from contextlib import asynccontextmanager
import logging

from fastapi import FastAPI

from app.api.routes.health import router as health_router
from app.core.config import get_settings
from app.core.logging import configure_logging

logger = logging.getLogger(__name__)


@asynccontextmanager
async def lifespan(_: FastAPI):
    """Run application startup and shutdown hooks."""
    configure_logging()
    logger.info("Starting %s", get_settings().app_name)
    yield
    logger.info("Shutting down %s", get_settings().app_name)


settings = get_settings()
app = FastAPI(
    title=settings.app_name,
    version="0.1.0",
    description="Enterprise knowledge intelligence API.",
    lifespan=lifespan,
)
app.include_router(health_router, prefix=settings.api_v1_prefix)


@app.get("/", tags=["root"])
def root() -> dict[str, str]:
    """Expose a small API welcome response."""
    return {"message": "NexusIQ API is running"}
