from fastapi import FastAPI

from controllers.location_controller import LocationController
from exceptions.error_handlers import register_error_handlers
from services.location_service import LocationService


def create_app(location_service: LocationService) -> FastAPI:
    """Create the HTTP application with an injected location service."""

    app = FastAPI(
        title="Food Finder Location Service",
        version="1.0.0",
    )
    location_controller = LocationController(location_service)
    app.include_router(location_controller.router)
    register_error_handlers(app)

    @app.get("/health")
    async def health() -> dict[str, str]:
        return {"status": "ok", "service": "location-service"}

    return app
