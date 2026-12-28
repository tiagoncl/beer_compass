from opening_hours import OpeningHours

from beer_compass.models.beer_vendor import BeerVendor

FAVOURITES = [
    BeerVendor(
        name="Café Velasquez",
        latitude=41.1633222,
        longitude=-8.5916476,
        country_code="Portugal",
        hours=OpeningHours("Mo-Su 07:00-24:00"),
    ),
    BeerVendor(
        name="Mid Night Supermarket & Home Delivery",
        latitude=41.1487426,
        longitude=-8.6040937,
        country_code="Portugal",
        hours=OpeningHours("Mo-Su 14:00-05:00"),
    ),
    BeerVendor(
        name="Astronauta Food and Drinks",
        latitude=41.14723,
        longitude=-8.5916476,
        country_code="Portugal",
        hours=OpeningHours("Mo-Su 11:00-02:30"),
    ),
]