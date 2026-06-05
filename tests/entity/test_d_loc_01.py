"""FR-LOC-01 · Test ID D-LOC-01 — meter hub result coords (entity, Logic Track)."""

import pytest


def test_d_loc_01_blank_coords_row_major(g1_converter, g1_row_major_axes):
    # Given: G1 — meter 소스 2.5, 기본 registry + Converter
    # When: g1_converter.to_all_units("meter", 2.5)
    # Then: g1_row_major_axes 순서 row-major, 3키 완전, feet·yard 수치 일치
    pytest.fail("RED: D-LOC-01 — 구현 없음, 의도적 실패")
