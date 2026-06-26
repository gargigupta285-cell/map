"""Tests for backend.services.analysis.grid"""

from backend.services.analysis.grid import compute_grid


def test_compute_grid_returns_list():
    """compute_grid should return a list."""
    result = compute_grid(0.4, 0.3, 0.2, 0.1)
    assert isinstance(result, list)


def test_compute_grid_not_empty():
    """Grid should contain at least one point inside India."""
    result = compute_grid(0.4, 0.3, 0.2, 0.1)
    assert len(result) > 0


def test_compute_grid_cell_keys():
    """Each cell dict should have all 7 expected keys."""
    result = compute_grid(0.4, 0.3, 0.2, 0.1)
    expected_keys = {"lat", "lon", "total", "nuclear", "coastline", "water_stress", "population"}
    assert set(result[0].keys()) == expected_keys


def test_compute_grid_lat_lon_bounds():
    """All grid points should be within the India bounding box."""
    result = compute_grid(0.4, 0.3, 0.2, 0.1)
    for cell in result:
        assert 8.0 <= cell["lat"] <= 37.0
        assert 68.0 <= cell["lon"] <= 99.0
