import unittest

from application.location_service import LocationService
from domain.models import FoodPlace, UserLocation


class FakePlacesProvider:
    def __init__(self, places: list[FoodPlace]) -> None:
        self.places = places
        self.received_location: UserLocation | None = None

    async def search_food_nearby(
        self,
        location: UserLocation,
    ) -> list[FoodPlace]:
        self.received_location = location
        return self.places


class LocationServiceTests(unittest.IsolatedAsyncioTestCase):
    async def test_delegates_location_search_to_provider(self) -> None:
        expected_places = [
            FoodPlace(
                id="place-1",
                display_name="Maxwell Food Centre",
                formatted_address="1 Kadayanallur Street",
                location=UserLocation(lat=1.2803, lng=103.8448),
                rating=4.4,
            )
        ]
        provider = FakePlacesProvider(expected_places)
        service = LocationService(provider)
        location = UserLocation(lat=1.29027, lng=103.851959)

        places = await service.find_food_places(location)

        self.assertEqual(places, expected_places)
        self.assertEqual(provider.received_location, location)
