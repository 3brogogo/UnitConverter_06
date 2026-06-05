import pytest

from entity.converter import Converter, UnknownUnitError
from entity.length_unit import RatioLengthUnit
from entity.unit_registry import METER_TO_FEET, METER_TO_YARD, UnitRegistry, create_default_registry


@pytest.fixture
def registry() -> UnitRegistry:
    return create_default_registry()


@pytest.fixture
def converter(registry: UnitRegistry) -> Converter:
    return Converter(registry)


class TestMeterConversions:
    def test_one_meter_to_feet(self, converter: Converter) -> None:
        result = converter.to_all_units("meter", 1.0)
        assert result["feet"] == pytest.approx(METER_TO_FEET)

    def test_one_meter_to_yard(self, converter: Converter) -> None:
        result = converter.to_all_units("meter", 1.0)
        assert result["yard"] == pytest.approx(METER_TO_YARD)

    def test_two_and_half_meter(self, converter: Converter) -> None:
        result = converter.to_all_units("meter", 2.5)
        assert result["meter"] == pytest.approx(2.5)
        assert result["feet"] == pytest.approx(2.5 * METER_TO_FEET)
        assert result["yard"] == pytest.approx(2.5 * METER_TO_YARD)


class TestFeetConversions:
    def test_feet_to_meter(self, converter: Converter) -> None:
        result = converter.to_all_units("feet", METER_TO_FEET)
        assert result["meter"] == pytest.approx(1.0)

    def test_feet_to_yard(self, converter: Converter) -> None:
        result = converter.to_all_units("feet", METER_TO_FEET)
        assert result["yard"] == pytest.approx(METER_TO_YARD)


class TestYardConversions:
    def test_yard_to_meter(self, converter: Converter) -> None:
        result = converter.to_all_units("yard", METER_TO_YARD)
        assert result["meter"] == pytest.approx(1.0)

    def test_yard_to_feet(self, converter: Converter) -> None:
        result = converter.to_all_units("yard", METER_TO_YARD)
        assert result["feet"] == pytest.approx(METER_TO_FEET)


class TestUnknownUnit:
    def test_unknown_unit_raises(self, converter: Converter) -> None:
        with pytest.raises(UnknownUnitError, match="Unknown unit: cubit"):
            converter.to_all_units("cubit", 1.0)


class TestOcpExtension:
    def test_new_unit_without_modifying_converter(self) -> None:
        registry = create_default_registry()
        registry.register(RatioLengthUnit("cubit", 2.18722))
        converter = Converter(registry)

        result = converter.to_all_units("meter", 1.0)
        assert "cubit" in result
        assert result["cubit"] == pytest.approx(2.18722)
