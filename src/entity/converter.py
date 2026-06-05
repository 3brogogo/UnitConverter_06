from entity.unit_registry import UnitRegistry


class UnknownUnitError(ValueError):
    pass


class Converter:
    """SRP: meter 기준으로 모든 등록 단위로 변환."""

    def __init__(self, registry: UnitRegistry) -> None:
        self._registry = registry

    def to_all_units(self, source_unit: str, value: float) -> dict[str, float]:
        unit = self._registry.get(source_unit)
        if unit is None:
            raise UnknownUnitError(f"Unknown unit: {source_unit}")

        meter_value = unit.to_meter(value)
        return {
            registered.name: registered.from_meter(meter_value)
            for registered in self._registry.all_units()
        }
