import sys

from boundary.config_loader import load_registry
from boundary.output_formatter import OutputFormatter
from control.convert_length import ConvertLengthService
from control.input_parser import InputParser, InputParseError
from entity.converter import Converter, UnknownUnitError


def run(input_str: str | None = None, *, stdout=None) -> int:
    stdout = stdout or sys.stdout

    if input_str is None:
        input_str = input("Insert value for converting (ex: meter:2.5): ")

    registry = load_registry()
    service = ConvertLengthService(
        parser=InputParser(),
        converter=Converter(registry),
        registry=registry,
    )
    formatter = OutputFormatter()

    try:
        result = service.convert_from_string(input_str)
        print(formatter.format(result), file=stdout)
        return 0
    except (InputParseError, UnknownUnitError) as exc:
        print(str(exc), file=stdout)
        return 1


def main() -> None:
    raise SystemExit(run())
