"""HTTP error translation for the location API."""

from fastapi import FastAPI, Request
from fastapi.exceptions import RequestValidationError
from fastapi.responses import JSONResponse

from errors import PlacesProviderError

## Custom Registered Error Handlers.
def register_error_handlers(app: FastAPI) -> None:
    @app.exception_handler(RequestValidationError)
    async def validation_error_handler(
        _request: Request,
        error: RequestValidationError,
    ) -> JSONResponse:
        issues = [
            {
                "path": ".".join(str(part) for part in issue["loc"][1:]),
                "message": issue["msg"],
            }
            for issue in error.errors()
        ]
        return JSONResponse(
            status_code=400,
            content={
                "error": {
                    "code": "VALIDATION_ERROR",
                    "message": "Valid lat and lng values are required.",
                    "issues": issues,
                }
            },
        )

    @app.exception_handler(PlacesProviderError)
    async def provider_error_handler(
        _request: Request,
        _error: PlacesProviderError,
    ) -> JSONResponse:
        return JSONResponse(
            status_code=502,
            content={
                "error": {
                    "code": "PLACES_PROVIDER_ERROR",
                    "message": "The places provider is currently unavailable.",
                }
            },
        )
