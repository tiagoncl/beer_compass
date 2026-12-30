TYPICAL_HOURS_PT = {
    "supermarket": "Mo-Su 09:00-21:00",
    "convenience": "Mo-Su 09:00-22:00",
    "fuel": "Mo-Su 07:00-24:00",
    "cafe": "Mo-Sa 08:00-20:00",
    "restaurant": "Tu-Su 12:00-15:00, 19:00-22:00",
    "bar": "Mo-Su 18:00-02:00",
    "pub": "Mo-Su 17:00-02:00",
}
TYPICAL_HOURS_GB = {
    "supermarket": "Mo-Sa 08:00-21:00; Su 10:00-16:00",
    "convenience": "Mo-Su 07:00-22:00",
    "cafe": "Mo-Su 08:00-17:00",
    "restaurant": "Mo-Su 12:00-22:00",
    "bar": "Mo-Su 12:00-23:00",
    "pub": "Mo-Su 12:00-23:00",
}
TYPICAL_HOURS_DE = {
    "supermarket": "Mo-Sa 08:00-20:00",
    "convenience": "Mo-Sa 08:00-02:00",
    "kiosk": "Mo-Su 10:00-22:00",
    "fuel": "Mo-Su 06:00-22:00",
    "cafe": "Mo-Su 09:00-18:00",
    "restaurant": "Mo-Su 12:00-22:00",
    "bar": "Mo-Su 18:00-01:00",
    "pub": "Mo-Su 17:00-01:00",
    "biergarten": "Mo-Su 12:00-22:00",
}

TYPICAL_HOURS = {
    "PT": TYPICAL_HOURS_PT,
    "GB": TYPICAL_HOURS_GB,
    "DE": TYPICAL_HOURS_DE,
}


def apply_regional_schedules_if_original_missing(category, country_code):
    return TYPICAL_HOURS.get(country_code, {}).get(category)