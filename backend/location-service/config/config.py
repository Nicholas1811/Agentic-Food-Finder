"""Environment-backed service configuration."""

import os
from dataclasses import dataclass
from pathlib import Path

from dotenv import load_dotenv

DEFAULT_SEARCH_RADIUS_METERS = 1_500
MAX_SEARCH_RADIUS_METERS = 50_000
DEFAULT_REQUEST_TIMEOUT_SECONDS = 10.0


@dataclass(frozen=True, slots=True)
class Settings:
    google_maps_api_key: str
    search_radius_meters: int = DEFAULT_SEARCH_RADIUS_METERS
    request_timeout_seconds: float = DEFAULT_REQUEST_TIMEOUT_SECONDS

    @classmethod
    def from_environment(cls) -> "Settings":
        load_dotenv(Path(__file__).with_name(".env"))
        api_key = os.getenv("GOOGLE_MAPS_API_KEY", "").strip()

        if not api_key:
            raise RuntimeError("GOOGLE_MAPS_API_KEY is required.")

        try:
            radius = int(
                os.getenv(
                    "GOOGLE_PLACES_RADIUS_METERS",
                    str(DEFAULT_SEARCH_RADIUS_METERS),
                )
            )
            timeout = float(
                os.getenv(
                    "GOOGLE_PLACES_TIMEOUT_SECONDS",
                    str(DEFAULT_REQUEST_TIMEOUT_SECONDS),
                )
            )
        except ValueError as error:
            raise RuntimeError(
                "Google Places numeric configuration is invalid."
            ) from error

        if not 0 < radius <= MAX_SEARCH_RADIUS_METERS:
            raise RuntimeError(
                "GOOGLE_PLACES_RADIUS_METERS must be between 0 and 50000."
            )

        if timeout <= 0:
            raise RuntimeError(
                "GOOGLE_PLACES_TIMEOUT_SECONDS must be greater than 0."
            )

        return cls(
            google_maps_api_key=api_key,
            search_radius_meters=radius,
            request_timeout_seconds=timeout,
        )
