"""FastAPI application factory."""

import logging

from fastapi import FastAPI
from pydantic import BaseModel

from transient_ai import __version__
from transient_ai.config import Settings


class Health(BaseModel):
    status: str
    version: str


def create_app(settings: Settings | None = None) -> FastAPI:
    """Build the app. Tests can pass their own settings."""
    settings = settings or Settings()
    logging.basicConfig(level=settings.log_level)

    app = FastAPI(
        title="Transient AI",
        version=__version__,
        description="Drafts of transient study reports, with every number computed in code.",
    )

    @app.get("/health", tags=["meta"])
    def health() -> Health:
        """Liveness probe."""
        return Health(status="ok", version=__version__)

    return app
