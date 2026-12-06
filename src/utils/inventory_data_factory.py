"""Deterministic inventory records and helpers for isolated QA test data."""

from __future__ import annotations

from collections.abc import Iterable, Mapping

InventoryRecord = dict[str, object]

# Immutable row fixtures keep the baseline stable; callers receive fresh dicts.
_INVENTORY_FIELDS: tuple[str, ...] = (
    "asset_id",
    "asset_name",
    "health_score",
    "status",
)
_DEFAULT_INVENTORY_ROWS: tuple[tuple[str, str, int, str], ...] = (
    ("AST-001", "Pump A", 82, "Running"),
    ("AST-002", "Motor B", 46, "Inspection"),
    ("AST-003", "Fan C", 91, "Running"),
    ("AST-004", "Compressor D", 63, "Maintenance"),
)


def build_inventory_records() -> list[InventoryRecord]:
    """Return a fresh list of inventory dictionaries for each test."""
    return [
        dict(zip(_INVENTORY_FIELDS, row, strict=True))
        for row in _DEFAULT_INVENTORY_ROWS
    ]


def filter_inventory_records(
    records: Iterable[Mapping[str, object]],
    *,
    min_health_score: int | None = None,
    status: str | None = None,
) -> list[InventoryRecord]:
    """Return copied records matching the supplied health and status filters.

    Records without a numeric `health_score` are excluded when a minimum
    score is requested. Missing status keys are safely handled with `.get()`.
    """
    if min_health_score is not None and (
        isinstance(min_health_score, bool)
        or not isinstance(min_health_score, int)
        or not 0 <= min_health_score <= 100
    ):
        raise ValueError("min_health_score must be an integer from 0 to 100.")

    matches: list[InventoryRecord] = []
    for record in records:
        if status is not None and record.get("status") != status:
            continue

        if min_health_score is not None:
            score = record.get("health_score")
            if isinstance(score, bool) or not isinstance(score, int):
                continue
            if score < min_health_score:
                continue

        matches.append(dict(record))

    return matches


def unique_inventory_statuses(
    records: Iterable[Mapping[str, object]],
) -> tuple[str, ...]:
    """Return distinct, non-empty statuses in first-seen order."""
    seen: set[str] = set()
    statuses: list[str] = []

    for record in records:
        value = record.get("status")
        if isinstance(value, str) and value and value not in seen:
            seen.add(value)
            statuses.append(value)

    return tuple(statuses)
