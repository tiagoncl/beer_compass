from beer_compass.additional_rules.favorites import FAVOURITES
from beer_compass.additional_rules.regional_rule_checker import RegionalRuleChecker
from beer_compass.models.beer_vendor import BeerVendor

RADIUS_TO_TRY = [500, 1000]


class LocationManager:
    """Handles what locations in the pool of candidates are available"""

    def __init__(self, map_provider):
        self.map_provider = map_provider

    def get_recommendable_locations(self, current_location):
        here = (current_location.latitude, current_location.longitude)

        favourite_names = {p.name.casefold() for p in FAVOURITES}

        for radius in RADIUS_TO_TRY:
            # An open favourite in range wins
            favourites = [p for p in FAVOURITES if self.distance(here, p) <= radius and p.is_open()]
            if favourites:
                return min(favourites, key=lambda p: self.distance(here, p))

            candidates = self.map_provider.fetch_closest_candidates(
                latitude=here[0],
                longitude=here[1],
                radius_m=radius,
                n=1000,  # don't cut off open places behind closed ones
            )
            for candidate in candidates:  # closest first
                if candidate.name.casefold() in favourite_names:
                    continue  # your hours win, and that favourite isn't open
                if self.clears_regonal_rules(candidate):
                    return candidate

        return None

    def distance(self, here, place):
        return self.map_provider._distance(here, (place.latitude, place.longitude))

    def clears_regonal_rules(self, candidate_location:BeerVendor):
        return (candidate_location.is_open() and
                  RegionalRuleChecker.obeys_regional_rules(vendor=candidate_location))