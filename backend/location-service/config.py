"""Environment-backed service configuration."""

import os
from dataclasses import dataclass


@dataclass(frozen=True, slots=True)
class Settings:
    google_maps_api_key: str
    search_radius_meters: float = 1_500
    max_results: int = 10
    request_timeout_seconds: float = 10

    @classmethod
    def from_environment(cls) -> "Settings":
        api_key = os.getenv("GOOGLE_MAPS_API_KEY", "").strip()

        if not api_key:
            raise RuntimeError("GOOGLE_MAPS_API_KEY is required.")

        radius = float(os.getenv("GOOGLE_PLACES_RADIUS_METERS", "1500"))
        max_results = int(os.getenv("GOOGLE_PLACES_MAX_RESULTS", "10"))
        timeout = float(os.getenv("GOOGLE_PLACES_TIMEOUT_SECONDS", "10"))

        if not 0 < radius <= 50_000:
            raise RuntimeError(
                "GOOGLE_PLACES_RADIUS_METERS must be between 0 and 50000."
            )

        if not 1 <= max_results <= 20:
            raise RuntimeError(
                "GOOGLE_PLACES_MAX_RESULTS must be between 1 and 20."
            )

        if timeout <= 0:
            raise RuntimeError(
                "GOOGLE_PLACES_TIMEOUT_SECONDS must be greater than 0."
            )

        return cls(
            google_maps_api_key=api_key,
            search_radius_meters=radius,
            max_results=max_results,
            request_timeout_seconds=timeout,
        )
