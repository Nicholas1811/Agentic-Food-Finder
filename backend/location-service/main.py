import googlemaps
from fastapi import FastAPI

from app import create_app
from config import Settings
from services.location_service import LocationService


def build_app() -> FastAPI:
    """Compose production dependencies in one place."""

    settings = Settings.from_environment()
    google_maps_client = googlemaps.Client(
        key=settings.google_maps_api_key,
        timeout=settings.request_timeout_seconds,
    )
    location_service = LocationService(
        google_maps_client,
        search_radius_meters=settings.search_radius_meters,
    )
    return create_app(location_service)


app = build_app()
