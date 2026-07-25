import unittest

import httpx

from app import create_app
from domain.models import FoodPlace, UserLocation


class FakeLocationService:
    def __init__(self) -> None:
        self.received_location: UserLocation | None = None

    async def find_food_places(
        self,
        location: UserLocation,
    ) -> list[FoodPlace]:
        self.received_location = location
        return [
            FoodPlace(
                id="place-1",
                display_name="Maxwell Food Centre",
                formatted_address="1 Kadayanallur Street",
                location=UserLocation(lat=1.2803, lng=103.8448),
                rating=4.4,
                user_rating_count=1_000,
            )
        ]


class LocationApiTests(unittest.IsolatedAsyncioTestCase):
    async def asyncSetUp(self) -> None:
        self.service = FakeLocationService()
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
        self.assertEqual(body["places"][0]["id"], "place-1")
        self.assertEqual(
            body["places"][0]["display_name"],
            "Maxwell Food Centre",
        )
        self.assertEqual(
            self.service.received_location,
            UserLocation(lat=1.29027, lng=103.851959),
        )

    async def test_empty_lat_lng_returns_400(self) -> None:
        response = await self.client.post("/location", json={})

        self.assertEqual(response.status_code, 400)
        self.assertEqual(
            response.json()["error"]["code"],
            "VALIDATION_ERROR",
        )
        self.assertIsNone(self.service.received_location)

    async def test_out_of_range_coordinates_return_400(self) -> None:
        response = await self.client.post(
            "/location",
            json={"lat": 91, "lng": 181},
        )

        self.assertEqual(response.status_code, 400)
        self.assertIsNone(self.service.received_location)
