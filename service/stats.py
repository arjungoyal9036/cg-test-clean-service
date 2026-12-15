"""Small numeric helpers with explicit handling of empty input."""

from __future__ import annotations

from statistics import mean, median


def summary(values: list[float]) -> dict[str, float]:
    if not values:
        raise ValueError("values must not be empty")
    return {"mean": mean(values), "median": median(values), "min": min(values), "max": max(values)}
