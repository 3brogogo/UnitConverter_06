from typing import Protocol, runtime_checkable


@runtime_checkable
class LengthUnit(Protocol):
    @property
    def name(self) -> str: ...

    def to_meter(self, value: float) -> float: ...

    def from_meter(self, meter_value: float) -> float: ...


class RatioLengthUnit:
    """1 meter = units_per_meter of this unit."""

    def __init__(self, name: str, units_per_meter: float) -> None:
        self._name = name
        self._units_per_meter = units_per_meter

    @property
    def name(self) -> str:
        return self._name

    def to_meter(self, value: float) -> float:
        return value / self._units_per_meter

    def from_meter(self, meter_value: float) -> float:
        return meter_value * self._units_per_meter
