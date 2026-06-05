from control.convert_length import ConversionResult


class OutputFormatter:
    """SRP: 변환 결과 텍스트 포맷만 담당."""

    def __init__(self, decimal_places: int = 1) -> None:
        self._decimal_places = decimal_places

    def format(self, result: ConversionResult) -> str:
        lines = []
        source_value = self._format_number(result.source_value)

        for unit_name, converted_value in result.conversions.items():
            lines.append(
                f"{source_value} {result.source_unit} = "
                f"{self._format_number(converted_value)} {unit_name}"
            )

        return "\n".join(lines)

    def _format_number(self, value: float) -> str:
        return f"{round(value, self._decimal_places):.{self._decimal_places}f}"
