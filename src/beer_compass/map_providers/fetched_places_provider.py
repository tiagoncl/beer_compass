from math import asin, cos, radians, sin, sqrt

from opening_hours import OpeningHours

from beer_compass.models.beer_vendor import BeerVendor


class FetchedPlacesProvider:
    """Uses places the phone already downloaded."""

    def __init__(self, elements: list[dict]):
        self._places = [self._to_location(element) for element in elements]

    def fetch_closest_candidates(self, latitude, longitude, radius_m=500, n=1):
        here = (latitude, longitude)

        def distance(place):
            return self._distance(here, (place.latitude, place.longitude))

        nearby = [place for place in self._places if distance(place) <= radius_m]
        return sorted(nearby, key=distance)[:n]

    @staticmethod
    def _distance(a, b) -> float:
        lat1, lon1, lat2, lon2 = map(radians, (*a, *b))
        h = sin((lat2 - lat1) / 2) ** 2 + cos(lat1) * cos(lat2) * sin((lon2 - lon1) / 2) ** 2
        return 2 * 6_371_000 * asin(sqrt(h))

    @staticmethod
    def _to_location(element: dict) -> BeerVendor:
        tags = element.get("tags", {})
        point = element.get("center", element)  # buildings come with a "center"
        try:
            raw = tags.get("opening_hours")
            hours = OpeningHours(raw) if raw else None
        except Exception:  # malformed OSM data
            hours = None
        return BeerVendor(
            name=tags.get("name", "Unnamed beer source"),
            latitude=point["lat"],
            longitude=point["lon"],
            category=tags.get("amenity") or tags.get("shop") or "",
            hours=hours,
        )