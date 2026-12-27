from datetime import datetime

import requests

from beer_compass.models.geolocation import Geolocation


class IPGeolocationProvider:
    """Rough location from the public IP of the machine running this code."""

    URL = "http://ip-api.com/json/"

    def get_current_location(self) -> Geolocation:
        response = requests.get(self.URL, timeout=10)
        response.raise_for_status()
        data = response.json()
        return Geolocation(
            latitude=data["lat"], longitude=data["lon"],
            last_update=datetime.now()
        )
