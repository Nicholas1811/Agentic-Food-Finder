from typing import Protocol

from domain.models import FoodPlace, UserLocation


class PlacesProvider(Protocol):
    async def search_food_nearby(
        self,
        location: UserLocation,
    ) -> list[FoodPlace]: ...
