"""
Shared utility helpers.
"""


def clamp(value: float, lo: float = 0.0, hi: float = 100.0) -> float:
    """Clamp a value between lo and hi."""
    return max(lo, min(hi, value))


def round_coords(lat: float, lon: float, decimals: int = 1) -> tuple:
    """Round lat/lon to the given number of decimal places."""
    return round(lat, decimals), round(lon, decimals)
