
RADIUS_TO_TRY = [500, 1000]

class LocationManager:
    """Handles what locations in the pool of candidates are available, using a mapcache
     and not a map provider directly"""


    def get_recommendable_locations(self, current_location, map_provider):
        for radius in RADIUS_TO_TRY:
            candidates = map_provider.fetch_closest_candidates(
                latitude=current_location.latitude,
                longitude=current_location.longitude,
                radius_m=radius,
                n=1000,  # don't cut off open places behind closed ones
            )
            return next((c for c in candidates if c.is_open()), None)  # closest first

        return None

