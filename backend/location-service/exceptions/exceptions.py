"""Application exceptions exposed through HTTP error handlers."""


class GoogleMapsAPIError(Exception):
    """Raised when Google Maps cannot complete a Nearby Search."""

    code = "GOOGLE_MAPS_API_ERROR"
    status_code = 500
