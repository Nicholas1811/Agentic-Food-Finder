# Location Service

Small FastAPI wrapper around the official Google Maps Python SDK and its
Nearby Search method.

## Request flow

```text
POST /location
    → LocationController
    → LocationService
    → googlemaps.Client.places_nearby()
    → complete Google Maps response
```

The controller owns HTTP routing. The service owns the Google Maps call and
receives the SDK client through constructor injection.

## Structure

```text
location-service/
├── controllers/
│   └── location_controller.py
├── services/
│   └── location_service.py
├── tests/
│   ├── test_location_api.py
│   └── test_location_service.py
├── app.py
├── config.py
├── error_handlers.py
├── exceptions.py
├── main.py
└── models.py
```

## Run locally

```bash
python3 -m venv .venv
source .venv/bin/activate
pip install -r requirements-dev.txt
cp .env.example .env
uvicorn main:app --reload --port 3002
```

Set `GOOGLE_MAPS_API_KEY` in `.env` before starting the service.

## API

```text
POST /location
GET  /health
```

Example:

```bash
curl -X POST http://localhost:3002/location \
  -H "Content-Type: application/json" \
  -d '{"lat":1.3521,"lng":103.8198}'
```

The response retains Google's complete Nearby Search payload, including all
place-result fields and any additional top-level fields.

Missing or invalid coordinates return HTTP `400`:

```json
{
  "error": {
    "code": "VALIDATION_ERROR",
    "message": "Both lat and lng are required and must be valid."
  }
}
```

Google Maps SDK failures return HTTP `500`:

```json
{
  "error": {
    "code": "GOOGLE_MAPS_API_ERROR",
    "message": "Unable to retrieve nearby food places from Google Maps."
  }
}
```

## Tests

```bash
python3 -m unittest discover -s tests -v
```

Unit tests use `unittest.mock.Mock` for the Google SDK. HTTP integration tests
use `httpx.AsyncClient` with `unittest.mock.AsyncMock`. They do not make live
Google Maps requests.

## SDK documentation

- [Google Maps Services Python client](https://googlemaps.github.io/google-maps-services-python/docs/)
