import logging

from fastapi import FastAPI

from src.lifespan import lifespan
from src.handlers import exception_handlers
from src.router import router
from src.middleware import init_middleware

from src.config.logging import settings as logger_settings, logger_config

def get_app() -> FastAPI:
    if logger_settings.logging_on:
        logging.config.dictConfig(logger_config)  # noqa

    app = FastAPI(
        title="Incident tracker",
        description="App to track incidents",
        version="1.0.0",
        lifespan=lifespan,
        exception_handlers=exception_handlers,
    )

    app.include_router(router)

    @app.get("/health", tags=["Health Check"])
    def health_check():
        """
        A simple health check endpoint to confirm the API is running.
        """
        return {"status": "ok"}

    init_middleware(app)

    return app