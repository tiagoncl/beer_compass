from datetime import datetime
from dataclasses import dataclass


@dataclass
class Geolocation:
    latitude: float
    longitude: float
    last_update: datetime
