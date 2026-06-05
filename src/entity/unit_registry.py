from entity.length_unit import LengthUnit, RatioLengthUnit

METER_TO_FEET = 3.28084
METER_TO_YARD = 1.09361


class UnitRegistry:
    """OCP core: register units without changing Converter."""

    def __init__(self) -> None:
        self._units: dict[str, LengthUnit] = {}

    def register(self, unit: LengthUnit) -> None:
        self._units[unit.name] = unit

    def get(self, name: str) -> LengthUnit | None:
        return self._units.get(name)

    def all_units(self) -> tuple[LengthUnit, ...]:
        return tuple(self._units.values())


def create_default_registry() -> UnitRegistry:
    registry = UnitRegistry()
    registry.register(RatioLengthUnit("meter", 1.0))
    registry.register(RatioLengthUnit("feet", METER_TO_FEET))
    registry.register(RatioLengthUnit("yard", METER_TO_YARD))
    return registry
