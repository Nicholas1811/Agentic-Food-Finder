import unittest
from unittest.mock import Mock

import googlemaps
from googlemaps.exceptions import ApiError

from exceptions import GoogleMapsAPIError
from models import UserLocation
from services.location_service import (
    FOOD_PLACE_TYPE,
    GOOGLE_MAPS_ERROR_MESSAGE,
    LocationService,
)

GOOGLE_RESPONSE = {
    "html_attributions": [],
    "results": [
        {
            "business_status": "OPERATIONAL",
            "geometry": {
                "location": {"lat": 1.2803, "lng": 103.8448},
                "viewport": {
                    "northeast": {"lat": 1.281, "lng": 103.845},
                    "southwest": {"lat": 1.279, "lng": 103.844},
                },
            },
            "icon": "https://maps.gstatic.com/mapfiles/place_api/icons/v1/png_71/restaurant-71.png",
            "name": "Maxwell Food Centre",
            "opening_hours": {"open_now": True},
            "photos": [{"height": 1_000, "width": 1_500}],
            "place_id": "place-1",
            "plus_code": {"compound_code": "Singapore"},
            "price_level": 1,
            "rating": 4.4,
            "reference": "place-1",
            "types": ["restaurant", "food"],
            "user_ratings_total": 1_000,
            "vicinity": "1 Kadayanallur Street",
        }
    ],
    "status": "OK",
    "next_page_token": "next-page",
    "provider_metadata": {"source": "google"},
}


class LocationServiceTests(unittest.IsolatedAsyncioTestCase):
    def setUp(self) -> None:
        self.google_maps_client = Mock(spec=googlemaps.Client)
        self.service = LocationService(
            self.google_maps_client,
            search_radius_meters=1_500,
        )

    async def test_returns_complete_google_maps_response(self) -> None:
        self.google_maps_client.places_nearby.return_value = GOOGLE_RESPONSE
        location = UserLocation(lat=1.29027, lng=103.851959)

        response = await self.service.find_nearby_food(location)

        self.google_maps_client.places_nearby.assert_called_once_with(
            location=(location.lat, location.lng),
            radius=1_500,
            type=FOOD_PLACE_TYPE,
        )
        self.assertEqual(
            response.model_dump(exclude_none=True),
            GOOGLE_RESPONSE,
        )

    async def test_wraps_google_maps_sdk_errors(self) -> None:
        self.google_maps_client.places_nearby.side_effect = ApiError(
            "REQUEST_DENIED",
            "API key is invalid",
        )

        with self.assertRaisesRegex(
            GoogleMapsAPIError,
            GOOGLE_MAPS_ERROR_MESSAGE,
        ):
            await self.service.find_nearby_food(
                UserLocation(lat=1.29027, lng=103.851959)
            )

    def test_rejects_invalid_search_radius_early(self) -> None:
        with self.assertRaisesRegex(
            ValueError,
            "search_radius_meters must be greater than zero",
        ):
            LocationService(
                self.google_maps_client,
                search_radius_meters=0,
            )
