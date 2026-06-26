# API Reference

Base URL: `http://localhost:8000`

---

## GET /plants

Returns all 7 Indian nuclear power plants.

**Response** `200 OK`

```json
[
  {
    "name": "Kudankulam",
    "state": "Tamil Nadu",
    "lat": 8.1689,
    "lon": 77.7126,
    "mw": 2000
  }
]
```

---

## POST /score

Compute suitability scores for a single coordinate.

**Request Body**

```json
{
  "lat": 19.07,
  "lon": 72.87,
  "w_nuclear": 0.4,
  "w_coast": 0.3,
  "w_water": 0.2,
  "w_pop": 0.1
}
```

**Response** `200 OK`

```json
{
  "nuclear": 0,
  "coastline": 99.82,
  "water_stress": 90,
  "population": 85,
  "total": 56.45
}
```

---

## POST /grid

Compute the suitability grid over India (lat 8.5–36, lon 68.5–98, step 1.5).

**Request Body**

```json
{
  "w_nuclear": 0.4,
  "w_coast": 0.3,
  "w_water": 0.2,
  "w_pop": 0.1
}
```

**Response** `200 OK`

```json
[
  {
    "lat": 8.5,
    "lon": 74.0,
    "total": 52.3,
    "nuclear": 0,
    "coastline": 89.5,
    "water_stress": 50,
    "population": 40
  }
]
```

---

## Endpoint Map

```mermaid
graph LR
    A["Client"] -->|"GET /plants"| B["routes.py"]
    A -->|"POST /score"| B
    A -->|"POST /grid"| B
    B -->|plants| C["data/plants.py"]
    B -->|score| D["analysis/mcda.py"]
    B -->|grid| E["analysis/grid.py"]
    E --> D
```
