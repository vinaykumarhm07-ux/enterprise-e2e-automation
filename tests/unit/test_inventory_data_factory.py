"""Unit tests for deterministic inventory test-data helpers."""

import pytest

from src.utils.inventory_data_factory import (
    build_inventory_records,
    filter_inventory_records,
    unique_inventory_statuses,
)


def test_build_inventory_records_returns_list_of_independent_dictionaries() -> None:
    first = build_inventory_records()
    second = build_inventory_records()

    assert isinstance(first, list)
    assert len(first) == 4
    assert all(isinstance(record, dict) for record in first)

    first[0]["status"] = "Changed in this test"
    assert second[0]["status"] == "Running"


def test_filter_by_minimum_health_score() -> None:
    records = build_inventory_records()

    result = filter_inventory_records(records, min_health_score=60)

    assert [record["asset_name"] for record in result] == [
        "Pump A",
        "Fan C",
        "Compressor D",
    ]


def test_filter_by_status_and_minimum_health_score() -> None:
    records = build_inventory_records()

    result = filter_inventory_records(
        records,
        min_health_score=60,
        status="Running",
    )

    assert [record["asset_name"] for record in result] == ["Pump A", "Fan C"]


def test_missing_or_non_integer_health_scores_are_excluded_when_filtered() -> None:
    records = [
        {"asset_id": "AST-005", "status": "Running"},
        {"asset_id": "AST-006", "health_score": "70", "status": "Running"},
        {"asset_id": "AST-007", "health_score": 75, "status": "Running"},
    ]

    result = filter_inventory_records(records, min_health_score=50)

    assert [record["asset_id"] for record in result] == ["AST-007"]


@pytest.mark.parametrize("invalid_score", [-1, 101, True, "60"])
def test_invalid_minimum_health_score_raises_value_error(invalid_score: object) -> None:
    with pytest.raises(ValueError, match="integer from 0 to 100"):
        filter_inventory_records([], min_health_score=invalid_score)  # type: ignore[arg-type]


def test_filter_returns_copies_not_references_to_input_records() -> None:
    original = build_inventory_records()

    result = filter_inventory_records(original, status="Running")
    result[0]["status"] = "Changed in result"

    assert original[0]["status"] == "Running"


def test_unique_statuses_removes_duplicates_and_preserves_first_seen_order() -> None:
    records = [
        {"status": "Running"},
        {"status": "Inspection"},
        {"status": "Running"},
        {},
        {"status": "Maintenance"},
        {"status": ""},
    ]

    assert unique_inventory_statuses(records) == (
        "Running",
        "Inspection",
        "Maintenance",
    )


def test_unique_statuses_returns_tuple() -> None:
    assert isinstance(unique_inventory_statuses(build_inventory_records()), tuple)
