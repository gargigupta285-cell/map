"""Tests for backend.services.analysis.mcda"""

from backend.services.analysis.mcda import compute_suitability


def test_compute_suitability_returns_all_keys():
    """Result dict has exactly the 5 expected keys."""
    result = compute_suitability(19.07, 72.87, 0.4, 0.3, 0.2, 0.1)
    assert set(result.keys()) == {"nuclear", "coastline", "water_stress", "population", "total"}


def test_compute_suitability_total_in_range():
    """Total score should be between 0 and 100."""
    result = compute_suitability(19.07, 72.87, 0.4, 0.3, 0.2, 0.1)
    assert 0 <= result["total"] <= 100


def test_compute_suitability_zero_weights():
    """All-zero weights should produce total 0."""
    result = compute_suitability(19.07, 72.87, 0, 0, 0, 0)
    assert result["total"] == 0.0


def test_compute_suitability_single_weight():
    """With only nuclear weight, total should equal nuclear score."""
    result = compute_suitability(8.1689, 77.7126, 1, 0, 0, 0)
    assert result["total"] == result["nuclear"]
