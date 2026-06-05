"""FR-LOC-01 · Test ID D-LOC-01 — meter hub result coords (entity, Logic Track)."""

import pytest

from entity.blank_coords import find_blank_coords


def test_d_loc_01_blank_coords_row_major(
    g1_converter, g1_row_major_axes, g1_meter_to_feet, g1_meter_to_yard
):
    # Given: G1 — meter 소스 2.5, 기본 registry + Converter
    # When: g1_converter.to_all_units("meter", 2.5)
    result = g1_converter.to_all_units("meter", 2.5)
    # Then: g1_row_major_axes 순서 row-major, 3키 완전, feet·yard 수치 일치
    assert find_blank_coords(result) == []
    assert list(result.keys()) == list(g1_row_major_axes)
    assert len(result) == len(g1_row_major_axes)
    assert result["meter"] == pytest.approx(2.5)
    assert result["feet"] == pytest.approx(2.5 * g1_meter_to_feet)
    assert result["yard"] == pytest.approx(2.5 * g1_meter_to_yard)
