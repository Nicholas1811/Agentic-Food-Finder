import unittest
from unittest.mock import AsyncMock, Mock

import httpx

from app import create_app
from exceptions import GoogleMapsAPIError
from models import GoogleMapAPIResponse, UserLocation
from services.location_service import (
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
            },
            "name": "Maxwell Food Centre",
            "place_id": "place-1",
            "rating": 4.4,
            "types": ["restaurant", "food"],
            "user_ratings_total": 1_000,
            "vicinity": "1 Kadayanallur Street",
        }
    ],
    "status": "OK",
}


class LocationApiTests(unittest.IsolatedAsyncioTestCase):
    async def asyncSetUp(self) -> None:
        self.service = Mock(spec=LocationService)
        self.service.find_nearby_food = AsyncMock(
            return_value=GoogleMapAPIResponse.model_validate(
                GOOGLE_RESPONSE
            )
        )
        app = create_app(self.service)
        transport = httpx.ASGITransport(app=app)
        self.client = httpx.AsyncClient(
            transport=transport,
            base_url="http://test",
        )

    async def asyncTearDown(self) -> None:
        await self.client.aclose()

    async def test_successful_lat_lng_returns_places(self) -> None:
        response = await self.client.post(
            "/location",
            json={"lat": 1.29027, "lng": 103.851959},
        )

        self.assertEqual(response.status_code, 200)
        body = response.json()
        self.assertEqual(body["status"], "OK")
        self.assertEqual(
            body["results"][0]["name"],
            "Maxwell Food Centre",
        )
        self.service.find_nearby_food.assert_awaited_once_with(
            UserLocation(lat=1.29027, lng=103.851959),
        )

    async def test_empty_lat_lng_returns_400(self) -> None:
        response = await self.client.post("/location", json={})

        self.assertEqual(response.status_code, 400)
        self.assertEqual(
            response.json()["error"]["code"],
            "VALIDATION_ERROR",
        )
        self.service.find_nearby_food.assert_not_awaited()

    async def test_out_of_range_coordinates_return_400(self) -> None:
        response = await self.client.post(
            "/location",
            json={"lat": 91, "lng": 181},
        )

        self.assertEqual(response.status_code, 400)
        self.service.find_nearby_food.assert_not_awaited()

    async def test_google_maps_failure_returns_custom_500(self) -> None:
        self.service.find_nearby_food.side_effect = GoogleMapsAPIError(
            GOOGLE_MAPS_ERROR_MESSAGE
        )

        response = await self.client.post(
            "/location",
            json={"lat": 1.29027, "lng": 103.851959},
        )

        self.assertEqual(response.status_code, 500)
        self.assertEqual(
            response.json(),
            {
                "error": {
                    "code": "GOOGLE_MAPS_API_ERROR",
                    "message": GOOGLE_MAPS_ERROR_MESSAGE,
                }
            },
        )
