"""
GIS utilities for the nuclear-desalination project.

Single-file module for coordinate transforms, bounding boxes,
and geospatial helpers.  Keep everything here until complexity
warrants splitting.
"""

from typing import List, Tuple

from backend.services.scoring.distance import haversine_km


# India bounding box
INDIA_BBOX: Tuple[float, float, float, float] = (68.5, 8.5, 98.0, 36.0)
# (min_lon, min_lat, max_lon, max_lat)


def is_within_bbox(
    lat: float, lon: float, bbox: Tuple[float, float, float, float] = INDIA_BBOX,
) -> bool:
    """Check whether a point falls inside a bounding box."""
    min_lon, min_lat, max_lon, max_lat = bbox
    return min_lat <= lat <= max_lat and min_lon <= lon <= max_lon


def nearest_point(
    lat: float,
    lon: float,
    points: List[Tuple[float, float]],
) -> Tuple[int, float]:
    """
    Return (index, distance_km) of the nearest point in *points*
    to the query (lat, lon).
    """
    best_idx = 0
    best_dist = float("inf")
    for i, (plat, plon) in enumerate(points):
        d = haversine_km(lat, lon, plat, plon)
        if d < best_dist:
            best_dist = d
            best_idx = i
    return best_idx, best_dist
