"""
Pydantic response schemas.
"""

from typing import Dict, List

from pydantic import BaseModel


class PlantResponse(BaseModel):
    name: str
    state: str
    lat: float
    lon: float
    mw: int


class ScoreResponse(BaseModel):
    nuclear: float
    coastline: float
    water_stress: float
    population: float
    total: float


class GridCellResponse(BaseModel):
    lat: float
    lon: float
    total: float
    nuclear: float
    coastline: float
    water_stress: float
    population: float
