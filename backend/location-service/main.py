import httpx

from app import create_app
from application.location_service import LocationService
from config import Settings
from infrastructure.google_places import GooglePlacesProvider

# Dependency Injection from GooglePlacesProvider. GooglePlacesProvider is injected. Entry point of the application. 
settings = Settings.from_environment()
http_client = httpx.AsyncClient(timeout=settings.request_timeout_seconds)
places_provider = GooglePlacesProvider(
    api_key=settings.google_maps_api_key,
    http_client=http_client,
    radius_meters=settings.search_radius_meters,
    max_results=settings.max_results,
)
location_service = LocationService(places_provider)

app = create_app(location_service, http_client=http_client)
