"""
API routes — zero logic, only calls services.
"""

from typing import List

from fastapi import APIRouter

from backend.data.plants import NUCLEAR_PLANTS
from backend.schemas.requests import ScoreRequest, GridRequest
from backend.schemas.responses import PlantResponse, ScoreResponse, GridCellResponse
from backend.services.analysis.mcda import compute_suitability
from backend.services.analysis.grid import compute_grid

router = APIRouter()


@router.get("/plants", response_model=List[PlantResponse])
def get_plants():
    """Return all Indian nuclear plants."""
    return NUCLEAR_PLANTS


@router.post("/score", response_model=ScoreResponse)
def score(req: ScoreRequest):
    """Compute suitability scores for a single (lat, lon) point."""
    return compute_suitability(req.lat, req.lon, req.w_nuclear, req.w_coast, req.w_water, req.w_pop)


@router.post("/grid", response_model=List[GridCellResponse])
def grid(req: GridRequest):
    """Compute the suitability grid over India."""
    return compute_grid(req.w_nuclear, req.w_coast, req.w_water, req.w_pop)
