import datetime

from beer_compass.models.beer_vendor import BeerVendor


class RegionalRuleChecker:

    @staticmethod
    def obeys_regional_rules(vendor: BeerVendor):
        if vendor.country_code.lower() == "pt" and vendor.category == "gas":
            RegionalRuleChecker.portugal_gas_station_rules(vendor)
        return True



    @staticmethod
    def portugal_gas_station_rules(vendor: BeerVendor) ->bool:
        # In Portugal Fuel stations can't sell alcohol from midnight until 08:00
        if vendor.category == "fuel":
            return datetime.datetime.now().hour >= 8
        return True
