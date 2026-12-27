from beer_compass.map_providers.open_street_map_provider import OpenStreetMapProvider
from beer_compass.models.beer_vendor import BeerVendor



class FetchedPlacesProvider(OpenStreetMapProvider):
    """Uses places the phone already downloaded."""

    def __init__(self, elements: list[dict]):
        self._places = [self._to_location(element) for element in elements]

    def fetch_closest_candidates(
        self,
        latitude: float,
        longitude: float,
        radius_m: int = 500,
        n: int = 1,
    ) -> list[BeerVendor]:
        """Return up to n places within the radius, closest first (open or not)."""
        here = (latitude, longitude)

        def distance(place: BeerVendor) -> float:
            return self._distance(here, (place.latitude, place.longitude))

        nearby = [place for place in self._places if distance(place) <= radius_m]
        return sorted(nearby, key=distance)[:n]