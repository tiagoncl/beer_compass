from math import atan2, cos, degrees, radians, sin
from pathlib import Path
from types import SimpleNamespace

import uvicorn
from fastapi import FastAPI, HTTPException
from starlette.responses import FileResponse

from beer_compass.managers.location_manager import LocationManager
from beer_compass.map_providers.fetched_places_provider import FetchedPlacesProvider

app = FastAPI()

PAGE = Path(__file__).parent / "beer_compass" / "static" / "index.html"


def bearing(lat1: float, lon1: float, lat2: float, lon2: float) -> float:
    """Degrees from north to the target: 0 = north, 90 = east."""
    lat1, lon1, lat2, lon2 = map(radians, (lat1, lon1, lat2, lon2))
    x = sin(lon2 - lon1) * cos(lat2)
    y = cos(lat1) * sin(lat2) - sin(lat1) * cos(lat2) * cos(lon2 - lon1)
    return degrees(atan2(x, y)) % 360


@app.get("/")
def index():
    return FileResponse(PAGE)


@app.post("/get_closest_beer_location")
def get_closest_beer_location(latitude: float, longitude: float, elements: list[dict]):
    current = SimpleNamespace(latitude=latitude, longitude=longitude)
    location_manager = LocationManager(FetchedPlacesProvider(elements))
    place = location_manager.get_recommendable_locations(
        current
    )

    if place is None:
        raise HTTPException(status_code=404, detail="No open beer nearby")

    return {
        "name": place.name,
        "latitude": place.latitude,
        "longitude": place.longitude,
        "bearing": bearing(latitude, longitude, place.latitude, place.longitude),
        "closes_in": place.minutes_to_close(),
    }


if __name__ == "__main__":
    uvicorn.run(app, host="127.0.0.1", port=8000)