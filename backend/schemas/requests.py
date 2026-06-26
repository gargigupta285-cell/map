"""
Pydantic request schemas.
"""

from pydantic import BaseModel


class ScoreRequest(BaseModel):
    lat: float
    lon: float
    w_nuclear: float
    w_coast: float
    w_water: float
    w_pop: float


class GridRequest(BaseModel):
    w_nuclear: float
    w_coast: float
    w_water: float
    w_pop: float
