"""HTTP routes for nearby location searches."""

from fastapi import APIRouter

from dto.models import GoogleMapAPIResponse, UserLocation
from services.location_service import LocationService


class LocationController:
    """Translates HTTP requests into location service calls."""

    def __init__(self, location_service: LocationService) -> None:
        self._location_service = location_service
        self.router = APIRouter(prefix="/location", tags=["location"])
        self.router.add_api_route(
            "",
            self.find_nearby_food,
            methods=["POST"],
            response_model=GoogleMapAPIResponse,
            response_model_exclude_none=True,
        )

    async def find_nearby_food(
        self,
        location: UserLocation,
    ) -> GoogleMapAPIResponse:
        return await self._location_service.find_nearby_food(location)
