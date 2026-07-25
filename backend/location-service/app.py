from collections.abc import AsyncIterator
from contextlib import asynccontextmanager

from fastapi import FastAPI

from api.error_handlers import register_error_handlers
from api.routes import FindFoodPlacesUseCase, create_location_router

## Initialising the FastAPI App and registering routes and event handlers. 
def create_app(
    location_service: FindFoodPlacesUseCase,
    *,
    http_client: object | None = None,
) -> FastAPI:
    @asynccontextmanager
    async def lifespan(_app: FastAPI) -> AsyncIterator[None]:
        yield

        close = getattr(http_client, "aclose", None)
        if close is not None:
            await close()

    app = FastAPI(
        title="Food Finder Location Service",
        version="1.0.0",
        lifespan=lifespan,
    )
    app.include_router(create_location_router(location_service))
    register_error_handlers(app)

    @app.get("/health")
    async def health() -> dict[str, str]:
        return {"status": "ok", "service": "location-service"}

    return app
