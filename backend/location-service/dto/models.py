"""Pydantic v2 request and response models."""

from typing import Any

from pydantic import BaseModel, ConfigDict, Field


class UserLocation(BaseModel):
    """Coordinates supplied by the API caller."""

    model_config = ConfigDict(extra="forbid", allow_inf_nan=False)

    lat: float = Field(ge=-90, le=90)
    lng: float = Field(ge=-180, le=180)


class GoogleMapAPIResponse(BaseModel):
    """Unmodified Nearby Search response returned by Google Maps.

    Google may add fields to a place result over time. The response therefore
    retains arbitrary result fields and any additional top-level fields.
    """

    model_config = ConfigDict(extra="allow")

    status: str
    results: list[dict[str, Any]] = Field(default_factory=list)
    html_attributions: list[str] = Field(default_factory=list)
    next_page_token: str | None = None
    error_message: str | None = None
