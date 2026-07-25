"""Validated request and response models."""

from pydantic import BaseModel, ConfigDict, Field


class UserLocation(BaseModel):
    model_config = ConfigDict(extra="forbid", allow_inf_nan=False)

    lat: float = Field(ge=-90, le=90)
    lng: float = Field(ge=-180, le=180)


class FoodPlace(BaseModel):
    model_config = ConfigDict(extra="ignore")

    id: str
    display_name: str
    formatted_address: str | None = None
    location: UserLocation
    rating: float | None = None
    user_rating_count: int | None = None
    price_level: str | None = None
    primary_type: str | None = None
    google_maps_uri: str | None = None
    website_uri: str | None = None


class NearbyPlacesResponse(BaseModel):
    places: list[FoodPlace]
