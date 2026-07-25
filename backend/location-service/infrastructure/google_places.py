from collections.abc import Mapping
from typing import Any

import httpx

from domain.models import FoodPlace, UserLocation
from errors import PlacesProviderError
from ports.places_provider import PlacesProvider


class GooglePlacesProvider(PlacesProvider):
    _SEARCH_URL = "https://places.googleapis.com/v1/places:searchNearby"
    _FIELD_MASK = ",".join(
        (
            "places.id",
            "places.displayName",
            "places.formattedAddress",
            "places.location",
            "places.rating",
            "places.userRatingCount",
            "places.priceLevel",
            "places.primaryType",
            "places.googleMapsUri",
            "places.websiteUri",
        )
    )

    def __init__(
        self,
        *,
        api_key: str,
        http_client: httpx.AsyncClient,
        radius_meters: float,
        max_results: int,
    ) -> None:
        self._api_key = api_key
        self._http_client = http_client
        self._radius_meters = radius_meters
        self._max_results = max_results

    async def search_food_nearby(
        self,
        location: UserLocation,
    ) -> list[FoodPlace]:
        try:
            response = await self._http_client.post(
                self._SEARCH_URL,
                headers={
                    "Content-Type": "application/json",
                    "X-Goog-Api-Key": self._api_key,
                    "X-Goog-FieldMask": self._FIELD_MASK,
                },
                json={
                    "includedTypes": ["restaurant", "cafe", "bakery"],
                    "maxResultCount": self._max_results,
                    "rankPreference": "POPULARITY",
                    "locationRestriction": {
                        "circle": {
                            "center": {
                                "latitude": location.lat,
                                "longitude": location.lng,
                            },
                            "radius": self._radius_meters,
                        }
                    },
                },
            )
            response.raise_for_status()
        except httpx.HTTPError as error:
            raise PlacesProviderError(
                "Google Places could not complete the nearby search."
            ) from error

        try:
            payload = response.json()
            raw_places = payload.get("places", [])

            if not isinstance(raw_places, list):
                raise PlacesProviderError(
                    "Google Places returned an unexpected response."
                )

            return [
                self._to_food_place(place)
                for place in raw_places
                if isinstance(place, Mapping)
            ]
        except PlacesProviderError:
            raise
        except (KeyError, TypeError, ValueError) as error:
            raise PlacesProviderError(
                "Google Places returned an unexpected response."
            ) from error

    @staticmethod
    def _to_food_place(place: Mapping[str, Any]) -> FoodPlace:
        display_name = place.get("displayName")
        location = place.get("location")

        if not isinstance(display_name, Mapping) or not isinstance(
            location,
            Mapping,
        ):
            raise PlacesProviderError(
                "Google Places returned an incomplete place."
            )

        return FoodPlace(
            id=str(place["id"]),
            display_name=str(display_name["text"]),
            formatted_address=place.get("formattedAddress"),
            location=UserLocation(
                lat=location["latitude"],
                lng=location["longitude"],
            ),
            rating=place.get("rating"),
            user_rating_count=place.get("userRatingCount"),
            price_level=place.get("priceLevel"),
            primary_type=place.get("primaryType"),
            google_maps_uri=place.get("googleMapsUri"),
            website_uri=place.get("websiteUri"),
        )
