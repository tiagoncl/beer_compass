import datetime
from dataclasses import dataclass

from opening_hours import OpeningHours

FUEL_REOPENS_HOUR = 8

@dataclass
class BeerVendor:
    name: str
    latitude: float
    longitude: float
    hours: OpeningHours | None = None  # None means unknown
    category: str = ""

    def is_open(self) -> bool:
        if self.category == "fuel" and datetime.datetime.now().hour < FUEL_REOPENS_HOUR:
            return False
        return self.hours is not None and self.hours.is_open()
