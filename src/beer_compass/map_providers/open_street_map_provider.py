import socket
from math import radians, sin, cos, asin, sqrt

import requests
import urllib3.util.connection
from opening_hours import OpeningHours

from beer_compass.models.beer_vendor import BeerVendor

# Connect over IPv4 only, to try to fix "Network is unreachable" on Render
urllib3.util.connection.allowed_gai_family = lambda: socket.AF_INET

URL = "https://overpass-api.de/api/interpreter"
DEFAULT_RADIUS = 100

class OpenStreetMapProvider:

    def fetch_closest_candidates(
        self,
        latitude: float,
        longitude: float,
        radius_m: int = DEFAULT_RADIUS,
        n: int = 1
    ) -> list[BeerVendor]:
        """Return up to n places, closest first (open or not)."""
        around = f"(around:{radius_m},{latitude},{longitude})"
        query = f"""
        [out:json][timeout:25];
        (
            nwr["shop"~"^(supermarket|convenience|alcohol|beverages|kiosk|wine|deli|newsagent|general)$"]{around};
            nwr["amenity"~"^(bar|pub|biergarten|cafe|restaurant|fast_food|nightclub|fuel)$"]{around};
        );
        out center;
        """
        response = requests.post(
            URL,
            data={"data": query},
            headers={"User-Agent": "beer-compass/0.1"},
            timeout=30,
        )
        response.raise_for_status()

        candidates = [self._to_location(element) for element in
            response.json()["elements"]]
        candidates.sort(
            key=lambda c: self._distance(
                (latitude, longitude),
                (c.latitude, c.longitude)
            )
        )
        return candidates[:n]

    @staticmethod
    def _distance(a: tuple[float, float], b: tuple[float, float]) -> float:
        """Distance in metres (haversine)."""
        lat1, lon1, lat2, lon2 = map(radians, (*a, *b))
        h = (
            sin((lat2 - lat1) / 2) ** 2 + cos(lat1) * cos(lat2) * sin(
            (lon2 - lon1) / 2
        ) ** 2
        )
        return 2 * 6_371_000 * asin(sqrt(h))

    @classmethod
    def _to_location(cls, element: dict) -> BeerVendor:
        tags = element.get("tags", {})
        point = element.get("center", element)
        return BeerVendor(
            name=tags.get("name", "Unnamed beer source"),
            latitude=point["lat"],
            longitude=point["lon"],
            hours=cls._parse_open_hours(tags.get("opening_hours")),
        )
    @staticmethod
    def _parse_open_hours(raw_hours: str | None) -> OpeningHours | None:
        if not raw_hours:
            return None
        try:
            return OpeningHours(raw_hours)
        except Exception:  # malformed OSM data
            return None

