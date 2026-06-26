# Architecture

## System Overview

```mermaid
graph TB
    subgraph "FastAPI App"
        MAIN["main.py"]
        ROUTES["api/routes.py"]
    end

    subgraph "Schemas"
        REQ["schemas/requests.py"]
        RES["schemas/responses.py"]
    end

    subgraph "Services"
        subgraph "scoring/"
            DIST["distance.py"]
            COAST["coastline.py"]
            WATER["water.py"]
            POP["population.py"]
        end
        subgraph "analysis/"
            MCDA["mcda.py"]
            GRID["grid.py"]
        end
        GIS["gis.py"]
    end

    subgraph "Data"
        PLANTS["data/plants.py"]
    end

    subgraph "Utils"
        HELP["utils/helpers.py"]
    end

    MAIN --> ROUTES
    ROUTES --> REQ
    ROUTES --> RES
    ROUTES --> MCDA
    ROUTES --> GRID
    ROUTES --> PLANTS
    MCDA --> DIST
    MCDA --> COAST
    MCDA --> WATER
    MCDA --> POP
    GRID --> MCDA
    GRID --> DIST
    DIST --> PLANTS
    COAST --> DIST
    POP --> DIST
    GIS --> DIST
```

## Layer Responsibilities

| Layer | Files | Role |
|-------|-------|------|
| **API** | `routes.py` | Thin HTTP layer — zero logic, delegates to services |
| **Schemas** | `requests.py`, `responses.py` | Pydantic validation for request/response payloads |
| **Scoring** | `distance.py`, `coastline.py`, `water.py`, `population.py` | Individual criterion scorers |
| **Analysis** | `mcda.py`, `grid.py` | Composite scoring (MCDA) and spatial grid sweep |
| **GIS** | `gis.py` | Coordinate helpers, bounding box, nearest-point |
| **Data** | `plants.py` | Static dataset of 7 Indian nuclear plants |
| **Utils** | `helpers.py` | Shared small utilities (clamp, rounding) |

## Key Design Decisions

- **routes.py has zero logic** — it only calls services and returns results.
- **gis.py is a single file** — no subfolders until complexity warrants it.
- **Scoring modules are pure functions** — no state, no side effects.
- **Synthetic data for now** — coastline, water-stress, and population scores use simplified region-based heuristics.
