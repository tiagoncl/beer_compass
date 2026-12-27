from beer_compass.caching.map_cache import MapCache

RADIUS_TO_TRY = [500, 1000]

class LocationManager:
    """Handles what locations in the pool of candidates are available, using a mapcache
     and not a map provider directly"""


    def __init__(self, map_provider):
        self.map_cache = MapCache(map_provider)


    def get_recommendable_locations(self, current_location):
        for radius in RADIUS_TO_TRY:
            candidates = self.map_cache.fetch_closest_candidates(latitude=current_location.latitude, longitude=current_location.longitude, radius_m=radius, n=30)
            if any(candidates):
                for candidate in candidates:
                        if candidate.is_open():
                            return candidate

        return None


