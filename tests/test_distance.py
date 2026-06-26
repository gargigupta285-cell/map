"""Tests for backend.services.scoring.distance"""

from backend.services.scoring.distance import haversine_km, nuclear_score


def test_haversine_same_point():
    """Distance from a point to itself is 0."""
    assert haversine_km(19.07, 72.87, 19.07, 72.87) == 0.0


def test_haversine_known_pair():
    """Mumbai → Chennai ≈ 1030 km (rough sanity check)."""
    d = haversine_km(19.07, 72.87, 13.08, 80.27)
    assert 1000 < d < 1100


def test_nuclear_score_at_plant():
    """A point at Kudankulam should score 100."""
    assert nuclear_score(8.1689, 77.7126) == 100


def test_nuclear_score_far_away():
    """A point far from any plant should score 0."""
    assert nuclear_score(35.0, 68.5) == 0


def test_nuclear_score_within_5km():
    """A point very close to Kudankulam should score 85."""
    score = nuclear_score(8.17, 77.71)
    assert score in (85, 100)  # within ~0.2 km, could be exact
