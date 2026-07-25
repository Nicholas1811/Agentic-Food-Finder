"""Centralized FastAPI exception handlers."""

from fastapi import FastAPI, Request
from fastapi.exceptions import RequestValidationError
from fastapi.responses import JSONResponse

from exceptions import GoogleMapsAPIError


async def handle_validation_error(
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
                "message": "Both lat and lng are required and must be valid.",
                "issues": issues,
            }
        },
    )


async def handle_google_maps_error(
    _request: Request,
    error: GoogleMapsAPIError,
) -> JSONResponse:
    return JSONResponse(
        status_code=error.status_code,
        content={
            "error": {
                "code": error.code,
                "message": str(error),
            }
        },
    )


def register_error_handlers(app: FastAPI) -> None:
    app.add_exception_handler(
        RequestValidationError,
        handle_validation_error,
    )
    app.add_exception_handler(
        GoogleMapsAPIError,
        handle_google_maps_error,
    )
