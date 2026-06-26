"""
Suitability grid computation over India.
"""

from typing import Dict, List

from backend.services.scoring.distance import nuclear_score
from backend.services.analysis.mcda import compute_suitability


def compute_grid(
    w_nuclear: float,
    w_coast: float,
    w_water: float,
    w_pop: float,
) -> List[Dict[str, float]]:
    """
    Build a suitability grid over India.

    Loops lat 8.5→36 (step 1.5) × lon 68.5→98 (step 1.5), scores each
    point, and returns results for points roughly inside India (skips
    where total == 0 AND nuclear_score == 0).
    """
    results: List[Dict[str, float]] = []

    lat = 8.5
    while lat <= 36:
        lon = 68.5
        while lon <= 98:
            scores = compute_suitability(lat, lon, w_nuclear, w_coast, w_water, w_pop)

            if not (scores["total"] == 0 and nuclear_score(lat, lon) == 0):
                results.append({
                    "lat": round(lat, 1),
                    "lon": round(lon, 1),
                    "total": scores["total"],
                    "nuclear": scores["nuclear"],
                    "coastline": scores["coastline"],
                    "water_stress": scores["water_stress"],
                    "population": scores["population"],
                })

            lon += 1.5
        lat += 1.5

    return results
