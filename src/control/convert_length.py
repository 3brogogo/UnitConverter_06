from dataclasses import dataclass

from control.input_parser import InputParser, ParsedInput
from entity.converter import Converter, UnknownUnitError
from entity.unit_registry import UnitRegistry


@dataclass(frozen=True)
class ConversionResult:
    source_unit: str
    source_value: float
    conversions: dict[str, float]


class ConvertLengthService:
    """유스케이스 조율: 파싱 → 변환."""

    def __init__(
        self,
        parser: InputParser,
        converter: Converter,
        registry: UnitRegistry,
    ) -> None:
        self._parser = parser
        self._converter = converter
        self._registry = registry

    def convert_from_string(self, raw: str) -> ConversionResult:
        return self.convert(self._parser.parse(raw))

    def convert(self, parsed: ParsedInput) -> ConversionResult:
        if self._registry.get(parsed.unit) is None:
            raise UnknownUnitError(f"Unknown unit: {parsed.unit}")

        conversions = self._converter.to_all_units(parsed.unit, parsed.value)
        return ConversionResult(
            source_unit=parsed.unit,
            source_value=parsed.value,
            conversions=conversions,
        )
