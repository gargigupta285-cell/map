"""
Distance utilities and nuclear proximity scoring.
"""

import math

from backend.data.plants import NUCLEAR_PLANTS


def haversine_km(lat1: float, lon1: float, lat2: float, lon2: float) -> float:
    """Great-circle distance in km between two (lat, lon) points."""
    R = 6371.0
    lat1, lon1, lat2, lon2 = map(math.radians, [lat1, lon1, lat2, lon2])
    dlat = lat2 - lat1
    dlon = lon2 - lon1
    a = math.sin(dlat / 2) ** 2 + math.cos(lat1) * math.cos(lat2) * math.sin(dlon / 2) ** 2
    return R * 2 * math.asin(math.sqrt(a))


def nuclear_score(lat: float, lon: float) -> float:
    """
    Score based on distance to the nearest nuclear plant.

    0 km → 100, 0-5 km → 85, 5-10 km → 70, 10-15 km → 55,
    15-20 km → 40, 20-25 km → 25, beyond 25 km → 0.
    """
    min_dist = min(
        haversine_km(lat, lon, p["lat"], p["lon"]) for p in NUCLEAR_PLANTS
    )

    if min_dist == 0:
        return 100
    elif min_dist <= 5:
        return 85
    elif min_dist <= 10:
        return 70
    elif min_dist <= 15:
        return 55
    elif min_dist <= 20:
        return 40
    elif min_dist <= 25:
        return 25
    else:
        return 0
