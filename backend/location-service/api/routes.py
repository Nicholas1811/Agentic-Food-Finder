from typing import Protocol

from fastapi import APIRouter

from domain.models import (
    FoodPlace,
    NearbyPlacesResponse,
    UserLocation,
)


class FindFoodPlacesUseCase(Protocol):
    async def find_food_places(
        self,
        location: UserLocation,
    ) -> list[FoodPlace]: ...


def create_location_router(
    location_service: FindFoodPlacesUseCase,
) -> APIRouter:
    router = APIRouter(prefix="/location", tags=["location"])

    @router.post("", response_model=NearbyPlacesResponse)
    async def find_food_places(
        location: UserLocation,
    ) -> NearbyPlacesResponse:
        places = await location_service.find_food_places(location)
        return NearbyPlacesResponse(places=places)

    return router
