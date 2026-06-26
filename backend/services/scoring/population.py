"""
Population-demand scoring (synthetic).
"""

from backend.services.scoring.distance import haversine_km


def population_score(lat: float, lon: float) -> float:
    """
    Synthetic population-demand score.

    Within 100 km of Mumbai  → 85
    Within 100 km of Chennai → 85
    Within 100 km of Kolkata → 80
    Northern plains band     → 75
    Default                  → 40
    """
    if haversine_km(lat, lon, 19.07, 72.87) <= 100:
        return 85
    elif haversine_km(lat, lon, 13.08, 80.27) <= 100:
        return 85
    elif haversine_km(lat, lon, 22.57, 88.36) <= 100:
        return 80
    elif 25 <= lat <= 28 and 78 <= lon <= 87:
        return 75
    else:
        return 40
