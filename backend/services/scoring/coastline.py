"""
Coastline proximity scoring (synthetic).
"""

from backend.services.scoring.distance import haversine_km


def coastline_score(lat: float, lon: float) -> float:
    """
    Synthetic coastline proximity score.

    Uses simplified west coast (lon 73) and east coast (lon 80.5).
    Picks whichever coast is closer.  0 km → 100, drops linearly
    to 0 at 150 km.
    """
    dist_west = haversine_km(lat, lon, lat, 73.0)
    dist_east = haversine_km(lat, lon, lat, 80.5)
    dist = min(dist_west, dist_east)

    if dist >= 150:
        return 0
    return round(100 * (1 - dist / 150), 2)
