from math import atan2, cos, degrees, radians, sin
from pathlib import Path
from types import SimpleNamespace

import requests
import uvicorn
from fastapi import FastAPI, HTTPException
from starlette.responses import FileResponse

from beer_compass.geolocation_providers.ip_geolocation_provider import \
    IPGeolocationProvider
from beer_compass.managers.location_manager import LocationManager
from beer_compass.map_providers.open_street_map_provider import OpenStreetMapProvider

app = FastAPI()
map_provider = OpenStreetMapProvider()
location_manager = LocationManager(map_provider)


def bearing(lat1: float, lon1: float, lat2: float, lon2: float) -> float:
    """Degrees from north to the target: 0 = north, 90 = east."""
    lat1, lon1, lat2, lon2 = map(radians, (lat1, lon1, lat2, lon2))
    x = sin(lon2 - lon1) * cos(lat2)
    y = cos(lat1) * sin(lat2) - sin(lat1) * cos(lat2) * cos(lon2 - lon1)
    return degrees(atan2(x, y)) % 360

PAGE = Path(__file__).parent / "beer_compass" / "static" / "index.html"
@app.get("/")
def index():
    return FileResponse(PAGE)


@app.get("/get_closest_beer_location")
def get_closest_beer_location(latitude: float, longitude: float):
    #my_location = IPGeolocationProvider().get_current_location()
    current = SimpleNamespace(latitude=latitude, longitude=longitude)
    try:
        place = location_manager.get_recommendable_locations(current)
    except requests.RequestException as e:
        print(f"Overpass error: {e}", flush=True)
        raise HTTPException(status_code=502, detail="OpenStreetMap request failed")

    if place is None:
        raise HTTPException(status_code=404, detail="No open beer nearby")

    return {
        "name": place.name,
        "latitude": place.latitude,
        "longitude": place.longitude,
        "bearing": bearing(latitude, longitude, place.latitude, place.longitude),
    }


if __name__ == "__main__":
    uvicorn.run(app, host="127.0.0.1", port=8000)
