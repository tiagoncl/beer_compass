TYPICAL_HOURS_PT = {
    "supermarket": "Mo-Su 09:00-21:00",
    "convenience": "Mo-Su 09:00-22:00",
    "fuel": "Mo-Su 07:00-24:00",
    "cafe": "Mo-Sa 08:00-20:00",
    "restaurant": "Tu-Su 12:00-15:00, 19:00-22:00",
    "bar": "Mo-Su 18:00-02:00",
    "pub": "Mo-Su 17:00-02:00",
}

def apply_regional_schedules_if_original_missing(category):
    return TYPICAL_HOURS_PT.get(category)