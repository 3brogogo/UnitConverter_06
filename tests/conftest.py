"""Shared pytest fixtures — D-LOC-01 G1 (logic only, no domain helpers)."""

import pytest

from entity.converter import Converter
from entity.unit_registry import METER_TO_FEET, METER_TO_YARD, create_default_registry


@pytest.fixture
def g1_registry():
    """G1 — 기본 UnitRegistry (meter / feet / yard)."""
    return create_default_registry()


@pytest.fixture
def g1_converter(g1_registry):
    """G1 — 기본 Converter."""
    return Converter(g1_registry)


@pytest.fixture
def g1_row_major_axes():
    """G1 — 결과 좌표(row-major) 축 순서, blank 슬롯 없음."""
    return ("meter", "feet", "yard")


@pytest.fixture
def g1_meter_to_feet():
    return METER_TO_FEET


@pytest.fixture
def g1_meter_to_yard():
    return METER_TO_YARD
