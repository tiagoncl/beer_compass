from math import asin, cos, radians, sin, sqrt

import pytz
from opening_hours import OpeningHours
from tzfpy import get_tz

from beer_compass.additional_rules.typical_hours import \
    apply_regional_schedules_if_original_missing
from beer_compass.models.beer_vendor import BeerVendor

ZONE_TO_COUNTRY_CODE = {
    zone: code
    for code, zones in pytz.country_timezones.items()
    for zone in zones
}


class FetchedPlacesProvider:
    """Uses places the phone already downloaded."""

    def __init__(self, elements: list[dict]):
        country_code = self.get_element_country(elements)  # once per request
        self._places = [self._to_location(element, country_code) for element in elements]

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
    def get_element_country(elements: list[dict]) -> str | None:
        if not elements:
            return None
        point = elements[0].get("center", elements[0])
        zone = get_tz(point["lon"], point["lat"])  # longitude first
        return ZONE_TO_COUNTRY_CODE.get(zone)

    @staticmethod
    def _to_location(element: dict, country_code: str | None) -> BeerVendor:
        tags = element.get("tags", {})
        point = element.get("center", element)  # buildings come with a "center"
        category = tags.get("amenity") or tags.get("shop") or ""
        try:
            raw = tags.get("opening_hours")
            if not raw and country_code.lower() == "pt":
                raw = apply_regional_schedules_if_original_missing(category, country_code)
            hours = OpeningHours(raw) if raw else None
        except Exception:  # malformed OSM data
            hours = None
        return BeerVendor(
            name=tags.get("name", "Unnamed beer source"),
            latitude=point["lat"],
            longitude=point["lon"],
            country_code=country_code,
            category=category,
            hours=hours,
        )