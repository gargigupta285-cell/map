"""
Water-stress scoring (synthetic).
"""


def water_stress_score(lat: float, lon: float) -> float:
    """
    Synthetic water-stress score based on region buckets.

    Rajasthan / Gujarat belt → 90
    Southern Tamil Nadu      → 70
    Indo-Gangetic plain      → 55
    Northeast (lon > 88)     → 20
    Default                  → 50
    """
    if 20 <= lat <= 30 and 68 <= lon <= 78:
        return 90
    elif 8 <= lat <= 14 and 77 <= lon <= 81:
        return 70
    elif 24 <= lat <= 30 and 78 <= lon <= 88:
        return 55
    elif lon > 88:
        return 20
    else:
        return 50
