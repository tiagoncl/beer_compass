class PreciseGeolocationProvider:
    def __init__(self, lat: float, lon: float):
        self._location = (lat, lon)

    def get_current_location(self) -> tuple[float, float]:
        return self._location