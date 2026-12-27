from dataclasses import dataclass

from opening_hours import OpeningHours


@dataclass
class BeerVendor:
    name: str
    latitude: str
    longitude: str
    hours: OpeningHours | None = None  # None means unknown

    def is_open(self) -> bool:
        return self.hours is not None and self.hours.is_open()
