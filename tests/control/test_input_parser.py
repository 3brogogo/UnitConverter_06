import pytest

from control.input_parser import InputParseError, InputParser


@pytest.fixture
def parser() -> InputParser:
    return InputParser()


class TestValidInput:
    def test_parses_meter_value(self, parser: InputParser) -> None:
        parsed = parser.parse("meter:2.5")
        assert parsed.unit == "meter"
        assert parsed.value == pytest.approx(2.5)


class TestFormatErrors:
    def test_missing_colon(self, parser: InputParser) -> None:
        with pytest.raises(InputParseError, match="Invalid format"):
            parser.parse("meter2.5")

    def test_non_numeric_value(self, parser: InputParser) -> None:
        with pytest.raises(InputParseError, match="Invalid number"):
            parser.parse("meter:abc")


class TestValueErrors:
    def test_negative_value(self, parser: InputParser) -> None:
        with pytest.raises(InputParseError, match="Negative value not allowed"):
            parser.parse("meter:-1")
