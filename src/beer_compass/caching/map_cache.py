from datetime import datetime, timedelta

from beer_compass.models.geolocation import Geolocation  # adjust if needed


class MapCache:
    """Wraps a map provider and reuses its results while they're still useful."""

    MAX_AGE = timedelta(hours=24)
    MAX_MOVE_M = 100

    def __init__(self, map_provider):
        self.map_provider = map_provider
        self._fetched_at: Geolocation | None = None  # where and when
        self._radius_m = None
        self._places = []

    def fetch_closest_candidates(
        self, latitude: float, longitude: float,
        radius_m: int = 500, n: int = 1
    ):
        if not self._is_fresh(latitude, longitude, radius_m):
            self._places = self.map_provider.fetch_closest_candidates(
                latitude=latitude, longitude=longitude, radius_m=radius_m, n=1000
            )
            self._fetched_at = Geolocation(latitude, longitude, datetime.now())
            self._radius_m = radius_m

        # Sort again, because the user may have moved since the fetch
        return sorted(
            self._places,
            key=lambda p: self.map_provider._distance(
                (latitude, longitude), (p.latitude, p.longitude)
            ),
        )[:n]

    def _is_fresh(self, latitude: float, longitude: float, radius_m: int) -> bool:
        cached = self._fetched_at
        if cached is None or radius_m != self._radius_m:
            return False
        moved = self.map_provider._distance(
            (latitude, longitude), (cached.latitude, cached.longitude)
        )
        return moved <= self.MAX_MOVE_M and datetime.now() - cached.last_update <= self.MAX_AGE
