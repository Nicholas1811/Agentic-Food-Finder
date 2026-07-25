"""Nearby food search service."""

import googlemaps
from googlemaps import exceptions as googlemaps_exceptions
from pydantic import ValidationError
from starlette.concurrency import run_in_threadpool

from exceptions import GoogleMapsAPIError
from dto.models import GoogleMapAPIResponse, UserLocation

FOOD_PLACE_TYPE = "restaurant"
GOOGLE_MAPS_ERROR_MESSAGE = (
    "Unable to retrieve nearby food places from Google Maps."
)


class LocationService:
    """Calls Google Maps Nearby Search for a validated user location."""

    def __init__(
        self,
        google_maps_client: googlemaps.Client,
        *,
        search_radius_meters: int,
    ) -> None:
        if search_radius_meters <= 0:
            raise ValueError("search_radius_meters must be greater than zero.")

        self._google_maps_client = google_maps_client
        self._search_radius_meters = search_radius_meters

    async def find_nearby_food(
        self,
        location: UserLocation,
    ) -> GoogleMapAPIResponse:
        """Return Google's complete Nearby Search response."""

        try:
            response = await run_in_threadpool(
                self._google_maps_client.places_nearby,
                location=(location.lat, location.lng),
                radius=self._search_radius_meters,
                type=FOOD_PLACE_TYPE,
            )
            return GoogleMapAPIResponse.model_validate(response)
        except (
            googlemaps_exceptions.ApiError,
            googlemaps_exceptions.TransportError,
            googlemaps_exceptions.Timeout,
            ValidationError,
        ) as error:
            raise GoogleMapsAPIError(GOOGLE_MAPS_ERROR_MESSAGE) from error
