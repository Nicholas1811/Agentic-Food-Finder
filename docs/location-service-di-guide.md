# Location Service Architecture

The location service deliberately uses a small controller/service design.

```mermaid
flowchart LR
    Client[Postman or frontend]
    Controller[LocationController]
    Service[LocationService]
    SDK[googlemaps.Client]
    Google[Google Maps Nearby Search]

    Client -->|POST /location| Controller
    Controller --> Service
    Service --> SDK
    SDK --> Google
```

## Responsibilities

| Component | Responsibility |
| --- | --- |
| `LocationController` | Defines `/location` and translates HTTP input/output |
| `LocationService` | Calls Nearby Search and translates SDK failures |
| `googlemaps.Client` | Official Google Maps SDK client |
| `UserLocation` | Validates latitude and longitude at runtime |
| `GoogleMapAPIResponse` | Preserves Google's complete response |
| Error handlers | Convert validation and Google failures into HTTP errors |

## Dependency injection

Only the external SDK client is injected into the service:

```python
google_maps_client = googlemaps.Client(key=api_key)

location_service = LocationService(
    google_maps_client,
    search_radius_meters=1500,
)
```

The service is then injected into the controller when the application starts:

```python
app = create_app(location_service)
```

No protocol, provider wrapper, component scanning, or dependency-injection
framework is used.

## Why inject the SDK client?

The SDK client is an external dependency. Constructor injection allows unit
tests to replace it with `unittest.mock.Mock`:

```python
google_maps_client = Mock(spec=googlemaps.Client)
location_service = LocationService(
    google_maps_client,
    search_radius_meters=1500,
)
```

This keeps tests deterministic and prevents API calls or billing.

## Request flow

```mermaid
sequenceDiagram
    participant Client
    participant Controller as LocationController
    participant Service as LocationService
    participant SDK as googlemaps.Client
    participant Google as Google Maps

    Client->>Controller: POST /location
    Controller->>Service: find_nearby_food(location)
    Service->>SDK: places_nearby(...)
    SDK->>Google: Nearby Search request
    Google-->>SDK: Complete Google response
    SDK-->>Service: dict
    Service-->>Controller: GoogleMapAPIResponse
    Controller-->>Client: HTTP 200
```

Missing coordinates are rejected by Pydantic before the service is called.
Google SDK failures are converted into `GoogleMapsAPIError` and returned as a
custom HTTP `500` response.
