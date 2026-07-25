# Location Service

FastAPI service that finds nearby restaurants, cafes, and bakeries through the
Google Places Nearby Search API.

## Run locally

```bash
python3 -m venv .venv
source .venv/bin/activate
pip install -r requirements.txt
export GOOGLE_MAPS_API_KEY="your-key"
uvicorn main:app --reload --port 3002
```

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

Missing, non-numeric, non-finite, or out-of-range coordinates return HTTP 400.

## Structure

```text
location-service/
├── api/
├── application/
├── domain/
├── infrastructure/
├── ports/
├── main.py
├── app.py
├── errors.py
└── config.py
```

## Tests

```bash
python3 -m unittest discover -s tests -v
```
