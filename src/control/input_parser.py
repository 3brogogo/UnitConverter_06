from dataclasses import dataclass


@dataclass(frozen=True)
class ParsedInput:
    unit: str
    value: float


class InputParseError(ValueError):
    pass


class InputParser:
    """SRP: unit:value 문자열 파싱·입력 검증만 담당."""

    def parse(self, raw: str) -> ParsedInput:
        if ":" not in raw:
            raise InputParseError("Invalid format. Use unit:value (ex: meter:2.5)")

        unit, value_str = raw.split(":", 1)
        unit = unit.strip()
        value_str = value_str.strip()

        if not unit:
            raise InputParseError("Invalid format. Use unit:value (ex: meter:2.5)")

        try:
            value = float(value_str)
        except ValueError as exc:
            raise InputParseError(f"Invalid number: {value_str}") from exc

        if value < 0:
            raise InputParseError(f"Negative value not allowed: {value}")

        return ParsedInput(unit=unit, value=value)
