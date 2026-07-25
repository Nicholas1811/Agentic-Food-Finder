from domain.models import FoodPlace, UserLocation
from ports.places_provider import PlacesProvider

#Location Service object, used to conduct DI.
class LocationService:
    def __init__(self, places_provider: PlacesProvider) -> None:
        self._places_provider = places_provider

    async def find_food_places(
        self,
        location: UserLocation,
    ) -> list[FoodPlace]:
        return await self._places_provider.search_food_nearby(location)
