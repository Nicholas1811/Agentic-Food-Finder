import json
import unittest

import httpx

from domain.models import UserLocation
from infrastructure.google_places import GooglePlacesProvider


class GooglePlacesProviderTests(unittest.IsolatedAsyncioTestCase):
    async def test_builds_nearby_search_and_maps_response(self) -> None:
        def handler(request: httpx.Request) -> httpx.Response:
            payload = json.loads(request.content)

            self.assertEqual(
                str(request.url),
                "https://places.googleapis.com/v1/places:searchNearby",
            )
            self.assertEqual(request.headers["X-Goog-Api-Key"], "test-key")
            self.assertIn(
                "places.displayName",
                request.headers["X-Goog-FieldMask"],
            )
            self.assertEqual(
                payload["locationRestriction"]["circle"]["center"],
                {"latitude": 1.3521, "longitude": 103.8198},
            )
            self.assertEqual(payload["maxResultCount"], 10)
            self.assertIn("restaurant", payload["includedTypes"])

            return httpx.Response(
                200,
                json={
                    "places": [
                        {
                            "id": "place-1",
                            "displayName": {"text": "Sample Restaurant"},
                            "formattedAddress": "Singapore",
                            "location": {
                                "latitude": 1.35,
                                "longitude": 103.82,
                            },
                            "rating": 4.5,
                            "userRatingCount": 42,
                            "primaryType": "restaurant",
                        }
                    ]
                },
            )

        client = httpx.AsyncClient(transport=httpx.MockTransport(handler))
        self.addAsyncCleanup(client.aclose)
        provider = GooglePlacesProvider(
            api_key="test-key",
            http_client=client,
            radius_meters=1_500,
            max_results=10,
        )

        places = await provider.search_food_nearby(
            UserLocation(lat=1.3521, lng=103.8198)
        )

        self.assertEqual(len(places), 1)
        self.assertEqual(places[0].display_name, "Sample Restaurant")
        self.assertEqual(places[0].primary_type, "restaurant")
