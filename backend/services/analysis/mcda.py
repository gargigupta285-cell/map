"""
Multi-Criteria Decision Analysis (MCDA) — weighted composite scoring.
"""

from typing import Dict

from backend.services.scoring.distance import nuclear_score
from backend.services.scoring.coastline import coastline_score
from backend.services.scoring.water import water_stress_score
from backend.services.scoring.population import population_score


def compute_suitability(
    lat: float,
    lon: float,
    w_nuclear: float,
    w_coast: float,
    w_water: float,
    w_pop: float,
) -> Dict[str, float]:
    """
    Weighted composite suitability score.

    Returns a dict with individual sub-scores and the weighted average total.
    """
    n = nuclear_score(lat, lon)
    c = coastline_score(lat, lon)
    w = water_stress_score(lat, lon)
    p = population_score(lat, lon)

    total_weight = w_nuclear + w_coast + w_water + w_pop
    if total_weight == 0:
        total = 0.0
    else:
        total = (n * w_nuclear + c * w_coast + w * w_water + p * w_pop) / total_weight

    return {
        "nuclear": n,
        "coastline": c,
        "water_stress": w,
        "population": p,
        "total": round(total, 2),
    }
