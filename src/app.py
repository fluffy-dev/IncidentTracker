from fastapi import FastAPI

from src.lifespan import lifespan
from src.handlers import exception_handlers
from src.router import router

def get_app() -> FastAPI:
    app = FastAPI(
        title="Incident tracker",
        description="App to track incidents",
        version="1.0.0",
        lifespan=lifespan,
        exception_handlers=exception_handlers,
    )

    app.include_router(router)


    return app