# Request Flow

## Single-Point Scoring

```mermaid
sequenceDiagram
    participant Client
    participant Routes as routes.py
    participant MCDA as mcda.py
    participant Dist as distance.py
    participant Coast as coastline.py
    participant Water as water.py
    participant Pop as population.py
    participant Plants as plants.py

    Client->>Routes: POST /score {lat, lon, weights}
    Routes->>MCDA: compute_suitability(lat, lon, w...)
    MCDA->>Dist: nuclear_score(lat, lon)
    Dist->>Plants: NUCLEAR_PLANTS
    Plants-->>Dist: plant list
    Dist-->>MCDA: nuclear score
    MCDA->>Coast: coastline_score(lat, lon)
    Coast-->>MCDA: coastline score
    MCDA->>Water: water_stress_score(lat, lon)
    Water-->>MCDA: water stress score
    MCDA->>Pop: population_score(lat, lon)
    Pop-->>MCDA: population score
    MCDA-->>Routes: {nuclear, coastline, water_stress, population, total}
    Routes-->>Client: 200 JSON response
```

## Grid Computation

```mermaid
sequenceDiagram
    participant Client
    participant Routes as routes.py
    participant Grid as grid.py
    participant MCDA as mcda.py
    participant Dist as distance.py

    Client->>Routes: POST /grid {weights}
    Routes->>Grid: compute_grid(w...)
    loop lat 8.5→36, lon 68.5→98 (step 1.5)
        Grid->>MCDA: compute_suitability(lat, lon, w...)
        MCDA-->>Grid: scores dict
        Grid->>Dist: nuclear_score(lat, lon)
        Dist-->>Grid: score (filter check)
    end
    Grid-->>Routes: list of scored cells
    Routes-->>Client: 200 JSON array
```

## Plants Listing

```mermaid
sequenceDiagram
    participant Client
    participant Routes as routes.py
    participant Plants as plants.py

    Client->>Routes: GET /plants
    Routes->>Plants: NUCLEAR_PLANTS
    Plants-->>Routes: list of 7 dicts
    Routes-->>Client: 200 JSON array
```
