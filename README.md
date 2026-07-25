# Food Finder

Food Finder is a microservice-based application for discovering nearby food
places. The current backend provides user management and location-based place
search through Google Places. The longer-term product direction includes
AI-generated venue insights, review summaries, and an interactive map/list
experience.

## Current status

| Component | Technology | Status |
| --- | --- | --- |
| User service | Express, TypeScript, Prisma, PostgreSQL | Implemented |
| Location service | FastAPI, Pydantic, Google Places API | Implemented |
| Frontend | Not selected | Planned |
| Food listing AI service | Redis, MongoDB | Planned |
| AI agent service | LLM and web-search integrations | Planned |

## Architecture

```text
Client
  ├── User Service ────────── PostgreSQL / Supabase
  └── Location Service ───── Google Places API
```

The services use layered boundaries, dependency injection, runtime validation,
and interfaces around infrastructure dependencies. The location service is
stateless and does not store user coordinates.

## Repository structure

```text
food-finder/
├── backend/
│   ├── user-service/       Express and Prisma user API
│   └── location-service/   FastAPI and Google Places API
├── docs/                   Product and architecture documentation
├── frontend/               Reserved for the future client
└── README.md
```

## Prerequisites

- Node.js 24 or newer
- npm
- Python 3.12 or newer
- A PostgreSQL-compatible database, such as Supabase
- A Google Cloud API key with Places API (New) enabled

## User service

The user service runs on `http://localhost:3001`.

### Configuration

```bash
cd backend/user-service
cp .env.example .env
```

Set the following values in `.env`:

```dotenv
NODE_ENV=development
HOST=0.0.0.0
PORT=3001
CORS_ORIGIN=*
DATABASE_URL=postgresql://user:password@pooled-host:5432/database
DIRECT_URL=postgresql://user:password@direct-host:5432/database
```

`DATABASE_URL` is used by the running application. `DIRECT_URL` is used by the
Prisma CLI for schema operations.

### Run locally

```bash
npm ci
npm run prisma:generate
npm run dev
```

When connecting Prisma to an existing database for the first time, introspect
it before creating migrations:

```bash
npx prisma db pull
npm run prisma:generate
```

### API

| Method | Path | Description | Success |
| --- | --- | --- | --- |
| POST | `/user` | Create a user | `201` |
| GET | `/user/:id` | Get a user | `200` |
| PATCH | `/user/:id` | Update one or more user fields | `200` |
| DELETE | `/user/:id` | Delete a user | `204` |
| GET | `/health` | Process health | `200` |
| GET | `/ready` | Service readiness | `200` |
| GET | `/version` | Service version | `200` |

The user routes are also available under `/api/v1/users` for compatibility.
Invalid input returns `400`, missing users return `404`, and duplicate
usernames return `400` with the `USERNAME_NOT_UNIQUE` error code.

### Test

```bash
npm test
npm run typecheck
npm run build
```

The tests inject fake services and repositories and do not write to the real
database.

### Docker

From the repository root:

```bash
docker build \
  -t food-finder-user-service \
  backend/user-service

docker run --rm \
  -p 3001:3001 \
  --env-file backend/user-service/.env \
  food-finder-user-service
```

The user-service image uses a multi-stage build and runs the production process
as a non-root user.

## Location service

The location service runs on `http://localhost:3002`.

### Configuration

```bash
cd backend/location-service
cp .env.example .env
```

Required and optional environment variables:

```dotenv
GOOGLE_MAPS_API_KEY=replace-with-your-api-key
GOOGLE_PLACES_RADIUS_METERS=1500
GOOGLE_PLACES_MAX_RESULTS=10
GOOGLE_PLACES_TIMEOUT_SECONDS=10
```

The service reads these values from the process environment. For a local shell:

```bash
set -a
source .env
set +a
```

### Run locally

```bash
python3 -m venv .venv
source .venv/bin/activate
pip install -r requirements.txt
uvicorn main:app --reload --port 3002
```

### API

| Method | Path | Description | Success |
| --- | --- | --- | --- |
| POST | `/location` | Find nearby restaurants, cafes, and bakeries | `200` |
| GET | `/health` | Service health | `200` |

Example request:

```bash
curl -X POST http://localhost:3002/location \
  -H "Content-Type: application/json" \
  -d '{"lat":1.3521,"lng":103.8198}'
```

Example response:

```json
{
  "places": [
    {
      "id": "place-id",
      "display_name": "Example Restaurant",
      "formatted_address": "Singapore",
      "location": {
        "lat": 1.3521,
        "lng": 103.8198
      },
      "rating": 4.5,
      "user_rating_count": 42,
      "price_level": "PRICE_LEVEL_MODERATE",
      "primary_type": "restaurant",
      "google_maps_uri": "https://maps.google.com/...",
      "website_uri": "https://example.com"
    }
  ]
}
```

Latitude must be between `-90` and `90`; longitude must be between `-180` and
`180`. Missing, non-numeric, non-finite, or out-of-range coordinates return
`400`. Upstream Google Places failures return `502`.

The implementation targets the
[Google Places Nearby Search (New)](https://developers.google.com/maps/documentation/places/web-service/nearby-search)
endpoint.

### Test

```bash
python3 -m unittest discover -s tests -v
```

Tests use fake application services and HTTP transports, so they do not call
Google Places or incur API charges.

## Documentation

- [Product requirements](docs/product-requirements.md)
- [High-level design](docs/high-level-design.md)
- [Low-level design](docs/low-level-design.md)
- [Business documentation](docs/business-documentation.md)

## Security

- Never commit `.env` files or API keys.
- Restrict the Google API key to the required APIs and deployment environment.
- Use separate development, test, and production credentials.
- Rotate any credential that has been exposed in source control or logs.

## License

No project-wide license has been selected yet.
